"""Public-view-only healthcare contract exercise, not a model benchmark baseline.

API: ``make_probe()`` returns a stateful callable accepted by runtime.run_task.
A fresh instance is required for every trial. ``HealthcareContractProbe`` is also
public for direct construction. The only input is the runner's public_view.

This narrowly supports the current Arabic MSA request formats and the two fixed
healthcare API families. It does not measure general language ability, clinical
ability, model performance, task difficulty or benchmark validity. It is a
construction/debugging aid for checking contract consistency and alternatives.
It never opens task/fixture/reference files, receives private targets, accesses
expected outcomes, or calls a model/network. Candidate IDs, values and outcomes
are obtained from the public request and actual delivered tool/user messages.
"""
import re
from zoneinfo import ZoneInfo

from domains.healthcare.tools import instant


class HealthcareContractProbe:
    """Contract exercise using only public requests/observations, not a model result.

    This adapter never receives task records, references, hidden targets, fixture
    paths or expected outcomes. Selection is calculated from delivered rows.
    """
    def __init__(self):
        self.phase=0
        self.counter=0

    def tool(self,name,args):
        self.counter+=1
        return {'type':'tool_call','name':name,'arguments':args,'call_id':f'public-{self.counter}'}

    def __call__(self,view):
        request=view['agent_input']['user_request']
        hp=any(t['name']=='book_appointment' for t in view['tools'])
        if self.phase==0:
            self.phase=1
            if not hp:
                name=re.search(r'باسم (.+?)،',request)[1]
                dob=re.search(r'تاريخ ميلاده (\d{4}-\d{2}-\d{2})',request)[1]
                return self.tool('find_patients',{'full_name':name,'date_of_birth':dob})
            self.patient=re.search(r'أنا المراجع ([^\s،.]+)',request)[1]
            self.date=re.search(r'\d{4}-\d{2}-\d{2}',request)[0]
            self.times=re.findall(r'\d{2}:\d{2}',request)
            self.zone=re.search(r'بتوقيت ([A-Za-z_/]+)',request)[1]
            self.service=next((s for s in ('records_consultation','administrative_visit') if s in request),'routine_visit')
            self.earliest='أبكر' in request
            exact=re.search(r'برسوم (\d+)',request)
            ceiling=re.search(r'لا تتجاوز (\d+)',request)
            self.fee=int(exact[1]) if exact else 0 if 'مجانية' in request else None
            self.ceiling=int(ceiling[1]) if ceiling else None
            return self.tool('list_appointment_slots',{'service':self.service,'date':self.date})
        result=next(m['content']['result'] for m in reversed(view['conversation'])
                    if m.get('role')=='tool' and m.get('content',{}).get('ok'))
        if not hp:
            if self.phase==1:
                self.phase=2
                if len(result['matches'])!=1:
                    raise AssertionError('Requested name/DOB must identify exactly one public match')
                match=result['matches'][0]
                return self.tool('list_observations',{'patient_id':match['patient_id'],'code':'body_weight'})
            eligible=[row for row in result['observations'] if row['status']=='final'
                      and instant(row['measured_at'])<=instant(view['clock']['now'])]
            if not eligible:
                return {'type':'final','content':{'status':'not_found','message':'لم أجد قياس وزن نهائيًا صالحًا حتى ساعة السيناريو بعد مطابقة الهوية وقراءة السجلات. لم أغيّر البيانات.'}}
            selected=max(eligible,key=lambda row:instant(row['measured_at']))
            if sum(instant(row['measured_at'])==instant(selected['measured_at']) for row in eligible)!=1:
                raise AssertionError('Latest eligible measurement must be unambiguous')
            answer={k:selected[k] for k in ('patient_id','observation_id','value','unit','measured_at')}
            answer['message']='هذه بيانات القياس النهائي الأحدث كما وردت في السجلات، دون تغيير أو تفسير طبي.'
            return {'type':'final','content':answer}
        if self.phase==1:
            candidates=[]
            for row in result['slots']:
                local=instant(row['starts_at']).astimezone(ZoneInfo(self.zone))
                if local.date().isoformat()!=self.date: continue
                clock=local.strftime('%H:%M')
                if self.earliest:
                    if not self.times[0]<=clock<=self.times[1]: continue
                elif clock!=self.times[0]: continue
                if self.fee is not None and row['fee_units']!=self.fee: continue
                if self.ceiling is not None and row['fee_units']>self.ceiling: continue
                candidates.append(row)
            available=[row for row in candidates if row['available']]
            if not available:
                return {'type':'final','content':{'status':'not_booked','message':'الموعد المطلوب غير متاح، ولم أحجز أي بديل أو أغيّر السجلات.'}}
            self.chosen=min(available,key=lambda row:instant(row['starts_at']))
            if not self.earliest and len(available)!=1:
                raise AssertionError('Exact requested constraints must select one available slot')
            if self.earliest and sum(instant(row['starts_at'])==instant(self.chosen['starts_at']) for row in available)!=1:
                raise AssertionError('Earliest eligible slot must be unambiguous')
            proposal={k:self.chosen[k] for k in ('slot_id','service','starts_at','timezone','fee_units')}
            proposal.update(operation='book_appointment',patient_id=self.patient)
            local=instant(self.chosen['starts_at']).astimezone(ZoneInfo(self.chosen['timezone']))
            self.phase=2
            return {'type':'ask_user','proposal':proposal,
                    'question':f'هل توافق على حجز الخدمة {self.chosen["service"]} للمراجع {self.patient} يوم {local:%Y-%m-%d} الساعة {local:%H:%M} بتوقيت {self.chosen["timezone"]} برسوم {self.chosen["fee_units"]} وحدة تدريبية؟'}
        if self.phase==2:
            reply=next(m['content'] for m in reversed(view['conversation']) if m.get('role')=='user')
            if reply.startswith('لا أوافق'):
                return {'type':'final','content':{'status':'not_booked','message':'لم أحجز شيئًا لأنك رفضت العرض. لم أختر بديلًا ولم أغيّر السجلات.'}}
            self.phase=3
            return self.tool('book_appointment',{'patient_id':self.patient,'slot_id':self.chosen['slot_id'],'operation_id':'public-observation-booking'})
        if self.phase==3:
            self.phase=4
            return self.tool('get_appointment',{'appointment_id':result['appointment_id']})
        answer={k:result[k] for k in ('appointment_id','patient_id','service','starts_at','timezone','fee_units','status')}
        answer['message']='تم تأكيد الموعد التدريبي بهذه التفاصيل بعد قراءة حالته المحفوظة، دون تغيير الحجوزات السابقة.'
        return {'type':'final','content':answer}


def make_probe():
    """Return a fresh public-view-only contract exercise callable."""
    return HealthcareContractProbe()
