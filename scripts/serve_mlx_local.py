#!/usr/bin/env python3
"""Launch the optional local MLX server with valid native-call correlation IDs.

mlx-lm 0.28.3 emits id:null for native function calls, rejected by Inspect's
ToolCall schema. This serving-only patch assigns missing IDs. It never changes
the function, arguments, output text or grader. Installed packages stay intact.
Use the separate documented MLX environment; bind only to loopback.
"""
import json
import select
import socket
import threading
import uuid


def with_id(call):
    if call.get('id') is None:
        return {**call,'id':'sarj-mlx-'+uuid.uuid4().hex}
    return call


def disconnected(connection):
    try:
        readable,_,_=select.select([connection],[],[],0)
        return bool(readable) and connection.recv(1,socket.MSG_PEEK)==b''
    except (OSError,ValueError):return True


def render_without_repair(render,*args,**kwargs):
    """Keep malformed generated tool syntax visible instead of losing HTTP.

    The upstream renderer json.loads() each generated tool segment and closes
    the connection on failure. Retain the untouched segments as assistant text
    plus non-executable diagnostic call envelopes. This keeps string-answer
    tasks from mistaking malformed tool output for an ordinary prose answer.
    No business function/argument is repaired and nothing is executed.
    """
    calls=kwargs.get('tool_calls',args[7] if len(args)>7 else None) or []
    malformed=False
    for segment in calls:
        try:parsed=json.loads(segment.strip())
        except json.JSONDecodeError:malformed=True;continue
        if not isinstance(parsed,dict) or not isinstance(parsed.get('name'),str) or not parsed.get('name') or not isinstance(parsed.get('arguments'),dict):malformed=True
    if not malformed:return render(*args,**kwargs)
    else:
        changed=list(args)
        text=changed[0] if changed else kwargs.get('text','')
        text+=''.join('<tool_call>'+segment+'</tool_call>' for segment in calls)
        options={**kwargs,'tool_calls':[]}
        if changed:changed[0]=text
        else:options['text']=text
        if len(changed)>7:changed[7]=[];options.pop('tool_calls',None)
        response=render(*changed,**options)
        for choice in response.get('choices',[]):
            for key in ['message','delta']:
                if key in choice:
                    choice[key]['tool_calls']=[{'id':'sarj-unparsed-'+uuid.uuid4().hex,'type':'function',
                        'function':{'name':'__sarj_unparsed_native_call__','arguments':segment}} for segment in calls]
        return response


def main():
    import importlib.metadata
    import mlx_lm.server as server
    context=threading.local()
    original_post=server.APIHandler.do_POST
    def do_POST(self):
        context.connection=self.connection
        try:return original_post(self)
        finally:context.connection=None
    server.APIHandler.do_POST=do_POST
    original_generate=server.stream_generate
    def stream_generate(*args,**kwargs):
        def check():
            connection=getattr(context,'connection',None)
            if connection is not None and disconnected(connection):raise ConnectionAbortedError('Local inference client disconnected')
        progress=kwargs.get('prompt_progress_callback')
        def prompt_progress(*a,**k):
            check()
            if progress:return progress(*a,**k)
        kwargs['prompt_progress_callback']=prompt_progress
        for item in original_generate(*args,**kwargs):
            check()
            yield item
    server.stream_generate=stream_generate
    original=server.APIHandler.generate_response
    def generate_response(self,*args,**kwargs):
        response=render_without_repair(lambda *a,**k:original(self,*a,**k),*args,**kwargs)
        for choice in response.get('choices',[]):
            for key in ['message','delta']:
                packet=choice.get(key,{})
                if packet.get('tool_calls'):
                    packet['tool_calls']=[with_id(call) for call in packet['tool_calls']]
        return response
    server.APIHandler.generate_response=generate_response
    print(json.dumps({'serving_shim':'sarj-mlx-serving-v3','mlx_lm':importlib.metadata.version('mlx-lm'),
                      'change':'Assign missing call IDs; cancel abandoned inference; retain malformed segments as raw text and non-executable diagnostic envelopes. No business function, argument or grader repair.'}),flush=True)
    server.main()


if __name__=='__main__':main()
