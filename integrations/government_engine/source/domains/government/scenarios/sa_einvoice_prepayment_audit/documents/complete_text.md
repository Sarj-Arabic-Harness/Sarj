# Complete retained sources

Derived text is reviewer-visible and model-readable through generic document tools. Original bytes remain authoritative; extraction and rights review are pending.

## SA-ZATCA-XML-STANDARD — Electronic Invoice XML Implementation Standard v1.2 (19 May 2023)

Original: <https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Documents/20230519_ZATCA_Electronic_Invoice_XML_Implementation_Standard_%20vF.pdf>

### Page 1

```text
L1: Version 1.2
L2: 1 / 72
L3: Zakat, Tax and Customs Authority (ZATCA)
L4: Electronic Invoice XML Implementation Standard to the E-Invoicing resolution dated 2023-05-19
L5: Version
L6: Date
L7: Updates
L8: 1.0
L9: 2021-05-28
L10: 1.1
L11: 2022-06-24
L12: Addition and deletion of business rules
L13: Amendments of file naming standard
L14: Amendments of references in rules
L15: 1.2
L16: 2023-05-19
L17: The summary of changes:
L18: •
L19: Included the charges specification (Optional to be used, only if
L20: charges are currently implemented on existing ERP solutions)
L21: •
L22: Include new functionality of Advanced payment specifications
L23: (required to be used if invoice was raised upon recieving advanced
L24: payment which has to be adjusted from a subsequent invoice)
L25: •
L26: Enhancements and simplifications
L27: •
L28: Alignment across e-invoicing documents
L29: Existing integrations DO NOT need to be amended in order to be
L30: successfully validated. All the changes are further enhancements and
L31: additional functionalities.
```

### Page 2

```text
L1: Version 1.2
L2: 2 / 72
L3: Table of Contents
L4: 1
L5: Context
L6: 4
L7: 1.1
L8: Document structure
L9: 4
L10: 1.2
L11: Audience
L12: 4
L13: 1.3
L14: Subset of ISO Codes and Standards aligned with
L15: 4
L16: 2
L17: Introduction
L18: 5
L19: 3
L20: Parties and roles
L21: 5
L22: 4
L23: Validation
L24: 5
L25: 2
L26: Data Dictionary Structure
L27: 8
L28: 5
L29: Invoicing Business process
L30: 9
L31: 5.1
L32: General invoicing process
L33: 9
L34: 5.2
L35: Invoice types
L36: 9
L37: 5.3
L38: Invoice indicators
L39: 9
L40: 6
L41: Invoice functionality
L42: 10
L43: 6.1
L44: Auditing
L45: 10
L46: 6.2
L47: VAT Reporting
L48: 10
L49: 6.3
L50: Invoice business requirements
L51: 11
L52: 7
L53: Semantic data types
L54: 12
L55: 7.1
L56: Introduction
L57: 12
L58: 7.2
L59: Primitive types
L60: 12
L61: 7.3
L62: Semantic data types
L63: 12
L64: 7.4
L65: The semantic model - UBL syntax
L66: 14
L67: 8
L68: Value added tax (VAT)
L69: 14
L70: 8.1
L71: Introduction
L72: 14
L73: 8.2
L74: Line VAT information
L75: 15
L76: 8.3
L77: Document level allowance and/or charge
L78: 15
L79: 8.4
L80: VAT Breakdown
L81: 15
L82: 8.5
L83: Invoice total VAT amount
L84: 15
L85: 9
L86: Calculation
L87: 16
L88: 9.1
L89: Introduction
L90: 16
L91: 9.2
L92: Calculation on invoice totals
L93: 16
L94: 9.3
L95: Calculation on invoice line level
L96: 17
L97: 9.4
L98: Calculation of allowance/charge amount
L99: 18
L100: 9.5
L101: Calculation of prepayment amount
L102: 20
L103: 9.6
L104: Calculation of VAT
L105: 26
L106: 10
L107: Rounding
L108: 29
L109: 11
L110: Code lists
L111: 30
L112: 11.1
L113: Introduction
L114: 30
```

### Page 3

```text
L1: Version 1.2
L2: 3 / 72
L3: 11.2
L4: Code lists for coded elements
L5: 30
L6: 11.2.1
L7: Code list for invoice type code (BT-3)
L8: 30
L9: 11.2.2
L10: Country code
L11: 31
L12: 11.2.3
L13: Currency code
L14: 32
L15: 11.2.4
L16: VAT categories code
L17: 32
L18: 11.2.5
L19: Payment means type code
L20: 34
L21: 11.2.6
L22: Recommended code list for units of measure
L23: 34
L24: 11.2.7
L25: Recommended code list for Reason for Allowances in an Invoice
L26: 34
L27: 11.2.8
L28: Recommended code list for Reason for Charges in an Invoice
L29: 34
L30: 12
L31: UBL schemas and namespaces
L32: 34
L33: 13
L34: Transaction Validation Rules
L35: 35
L36: 13.1
L37: Introduction
L38: 35
L39: 13.2
L40: Business Rules
L41: 35
L42: 13.2.1
L43: Business rules - integrity constraints (BR)
L44: 35
L45: 13.2.2
L46: Business rules – conditions (BR-CO)
L47: 38
L48: 13.2.3
L49: Business rules - VAT standard and reduced rate (BR-S)
L50: 39
L51: 13.2.4
L52: Business rules - VAT zero rate (BR-Z)
L53: 40
L54: 13.2.5
L55: Business rules - Exempted from VAT (BR-E)
L56: 41
L57: 13.2.6
L58: Business rules - Not subject to VAT (BR-O)
L59: 43
L60: 13.2.7
L61: Business rules – Code lists (BR-CL)
L62: 43
L63: 13.2.8
L64: Business rules – Decimals (BR-DEC)
L65: 45
L66: 13.3
L67: KSA Specific Rules
L68: 47
L69: 13.3.1
L70: KSA - business rules (BR-KSA)
L71: 47
L72: 13.3.2
L73: KSA – decimals rules (BR-KSA-DEC)
L74: 62
L75: 13.3.3
L76: KSA – code list (BR-KSA-CL)
L77: 63
L78: 13.3.4
L79: KSA – EN16931 (BR-KSA-EN16931)
L80: 66
L81: 13.3.5
L82: KSA – formats (BR-KSA-F)
L83: 68
L84: 14
L85: File Name Specification
L86: 71
L87: 15
L88: QR code specifications
L89: 72
L90: 16
L91: Electronic signature specifications
L92: 72
```

### Page 4

```text
L1: Version 1.2
L2: 4 / 72
L3: 1 Context
L4: This document contains the technical requirements for the syntax and the business content of the electronic
L5: invoice that taxpayers need to meet to comply with the “E-Invoicing” Resolution published by ZATCA.
L6: These requirements are based on definitions from ISO CEN/EN 16931:2017 and are enhanced as per the E-
L7: Invoicing resolution published.
L8: The requirements set out in this document, as per the published resolution, are the minimum set of
L9: requirements that must be complied with by suppliers and invoice generators. UBL and the ISO codes have
L10: many additional fields that are not included in this document. Suppliers and invoice generators are free to
L11: add additional fields when generating invoices, as long as the minimum set of requirements are met.
L12: 1.1
L13: Document structure
L14: This document is structured as follows:
L15: -
L16: Chapters 1 - 4 present general information on the business processes, requirements and
L17: functionalities of e-invoicing in an XML format
L18: -
L19: Chapter 5 presents the semantical data types
L20: -
L21: Chapters 7 - 8 present how VAT is calculated, total, net, and gross calculations, and rounding
L22: functionalities.
L23: -
L24: Chapter 9 presents details and links to all code lists used
L25: -
L26: Chapter 10 presents UBL schemas and namespaces
L27: -
L28: Chapter 11 presents validation phases
L29: -
L30: Chapter 12 presents validation rules and should be read in conjunction with ZATCA Electronic
L31: Invoicing Data Dictionary
L32: -
L33: Chapter 13 presents the technical schematron files associated with the electronic invoice
L34: -
L35: Chapter 14 presents the QR code specifications that will be used on the tax invoices
L36: -
L37: Chapter 15 presents electronic signature specifications
L38: 1.2
L39: Audience
L40: The audience for this document is ZATCA registered VAT Taxpayers generating VAT invoices and their service
L41: providers.
L42: These organizations may be:
L43: ● Service providers
L44: ● Taxpayers
L45: ● Software Developers
L46: More specifically, roles addressed are the following:
L47: ● ICT Architects
L48: ● ICT Developers
L49: ● Business Experts
L50: 1.3
L51: Subset of ISO Codes and Standards aligned with
L52: This document uses a subset of multiple global standards as the baseline with additional requirements as per
L53: the VAT regulations in the Kingdom:
```

### Page 5

```text
L1: Version 1.2
L2: 5 / 72
L3: ● UBL Electronic Invoice: Universal Business Language is an XML standard that details the technical
L4: XML fields and invoice structure.
L5: ● ISO EN16931: This standard is the ISO standard for e-invoice generation developed as an ISO global
L6: standard.
L7: ● UN/CEFACT Code List 1001: The coded lists of currencies, countries, regions, and other lists as per
L8: UN standards
L9: ● ISO 3166 issued by General Authority for Statistics: Country code standards used for any country
L10: references
L11: ● ISO 4217:2015: Currency code to be used for currency identifiers and tags
L12: ● UN/CEFACT code list 5305, D.16B: VAT categories code
L13: 2 Introduction
L14: This document will cover all covers the business rules and standards followed to create in the data dictionary
L15: for UBL XML Invoice format.
L16: The data dictionary document will cover all spreadsheet covers the required fields from ZATCA’s E-Invoicing
L17: Regulation. These two documents organized to conform to the EN 16931 electronic invoice standard. This
L18: document and the Data Dictionary are dependent on each other and should be shared read together.
L19: 3 Parties and roles
L20: The parties involved in the invoice transactions are:
L21: -
L22: Customer/Buyer – the customer and the invoice receiver are the same entity.
L23: -
L24: Supplier/Seller – the supplier and the invoice sender are the same entity.
L25: -
L26: ZATCA - the Tax Authority receiving invoices from Taxpayers either vial online means or during tax
L27: audit
L28: 4 Validation
L29: The validation process of the invoice XML associated with the mandated electronic invoice has the following
L30: phases in order to be marked as compliant:
L31: 1. Syntax validation (XML Well-formedness and validation against UBL schema)
L32: a. Check well-formedness
L33: b. Tag names and attributes must be correctly written and follow the UBL 2.1 sequence
L34: c. All UBL 2.1 mandatory elements must be present.
L35: d. The element’s contents must be according to the element’s type definition.
L36: 2. Content validation
L37: a. Validation against customized subset of EN 16931 rules
L38: It verifies that the content of the invoice XML file is compliant to this standard, such as:
L39: ● Valid codes for currencies, countries, tax etc.
L40: ● Mandatory elements
L41: ● Logical correlations between elements, i.e. calculations give the correct result etc.
L42: b. CIUS (Core Invoice Usage Specification) - Country qualified validation rules
L43: Applies only for invoices issued in a specific country. The rule is triggered by the given
L44: country code of the supplier (BT-40).
```

### Page 6

```text
L1: Version 1.2
L2: 6 / 72
L3: ● Example rule text: When the Supplier is from Saudi Arabia.
L4: ● Context that triggers the rule: Existence of transaction type cases
L5: The following diagram shows the priority of each business rule and requirements over the others
L6: As seen in the figure above, the EN 16931 standard will override UBL specifications in case of a
L7: conflict, and the KSA rules and business requirements  will override EN 16931 standard in case of a
L8: conflict.
L9: The following diagram illustrates the process used to determine whether the element is mandatory or
L10: optional
L11: Syntax
L12: Content validation
L13: UBL specifications
L14: Overrides
L15: Overrides
L16: EN 16931 standard
L17: KSA Rules &
L18: Business
```

### Page 7

```text
L1: Version 1.2
L2: 7 / 72
```

### Page 8

```text
L1: Version 1.2
L2: 8 / 72
L3: 2 Data Dictionary Structure
L4: The following table gives an overview on the Data Dictionary document spreadsheet structure:
L5: Data dictionary details
L6: Column
L7: Details
L8: A
L9: Business Term Name
L10: B
L11: Describes the business term
L12: C
L13: Mapping the business term with the e-invoicing resolution fields in annex (2)
L14: D
L15: ZATCA E-invoice Category
L16: E-F
L17: Business term group and ID in ISO CEN/EN 16931:2017 standard. The terms that are
L18: not in ISO CEN/EN 16931:2017 standard receives:
L19: - no group ID
L20: - a KSA term ID (ex: KSA-1)
L21: H-J
L22: UBL specifications for each business term:
L23: - Invoice (/ubl:Invoice/) tag
L24: - tag cardinality
L25: - data type
L26: L-M
L27: Business requirements and rules for each business term:
L28: - EN 16931 Rules
L29: - KSA specific rules
L30: O-U
L31: Saudi context for each business term:
L32: - status for each invoice type
L33: - specific format if it is the case
L34: V-W
L35: - Visibility on Invoice for Tax invoices and associated credit and debit notes
L36: - Visibility on human readable formats for Simplified Tax invoices and associated credit
L37: and debit notes
L38: Y-AA
L39: Field Characters Limits
L40: AB
L41: Example for each business term
```

### Page 9

```text
L1: Version 1.2
L2: 9 / 72
L3: 5 Invoicing Business process
L4: 5.1
L5: General invoicing process
L6: The invoicing process includes:
L7: -
L8: Issuing the invoice by the seller and subsequent audit, reporting, and approval by ZATCA for
L9: compliance.
L10: The invoicing process is:
L11: 1. A supplier/seller issues an invoice to register a sale.
L12: a. An invoice may either be a Tax Invoice or a Simplified Tax invoice.
L13: b. The invoice shall contain the fields and security features specified in this document.
L14: c. The invoice shall be stored by the taxpayer as part of their tax record
L15: 2. A supplier/seller issues a credit or debit note to correct issued invoices
L16: a. The note may either be structured like a Tax Invoice or like a Simplified Tax Invoice
L17: b. The note shall refer to one or more issued invoices
L18: c. The invoice shall be stored by the taxpayer as part of their tax record
L19: 3. The customer/buyer wishing to use the invoice or associated note for input VAT deduction receives
L20: the invoice or associated note
L21: a. The invoice or associated note is processed for deducting input VAT
L22: b. The invoice or associated note is stored as part of the taxpayer’s tax record
L23: 5.2
L24: Invoice types
L25: The electronic invoice types in the scope of this documentation are presented in the table below.
L26: Invoice type
L27: Description
L28: Tax Invoice
L29: A normal tax invoice as per KSA VAT regulations.
L30: Simplified Tax
L31: Invoice
L32: A simplified Tax Invoice may be issued for a Supply of Goods or services. A simplified
L33: tax invoice contains a lower number of fields as per KSA VAT regulation.
L34: Credit and Debit
L35: Note
L36: As per VAT regulations, a credit or debit note is issued for an existing invoice in cases
L37: such as Cancellation/Termination, Material change or alteration to nature of supply,
L38: alteration in previously agreed consideration for supply, return of goods. Such credit
L39: note or debit note shall include the information required by these Regulations to be
L40: shown on the Tax Invoice.
L41: A Credit or Debit note is either based on a Tax Invoice or a Simplified Tax Invoice and
L42: is subject to the same issuing requirements as the type of invoice on which it is based.
L43: 5.3
L44: Invoice indicators
L45: The electronic invoice may also exhibit one or more of several properties
L46: Invoice flags
L47: Description
L48: Third Party
L49: Flag indicating whether the invoice was created by a third party
L50: Self Billed
L51: The invoice is issued by the buyer instead of the supplier. It is only applicable in B2B
L52: scenarios. It will not have any effect on the fields, however its mandated that the
L53: invoice states that it is self-billed.
L54: Nominal
L55: The invoice is issued for goods that are provided without consideration as per KSA
L56: VAT regulation.
L57: Export
L58: The invoice is issued to a foreign buyer as per KSA VAT regulation.
```

### Page 10

```text
L1: Version 1.2
L2: 10 / 72
L3: Summary
L4: The invoice is issued for sales occurring over a period of time and occurs for some
L5: types of invoicing arrangements between seller and buyer.
L6: 6 Invoice functionality
L7: An invoice may support functions related to a number of related (internal) business processes. This
L8: documentation supports the following functions:
L9: -
L10: VAT reporting
L11: -
L12: Auditing
L13: In the following chapters an assessment is made of what information is needed for each of the functions
L14: listed above and whether it is in scope or out of scope for this documentation.
L15: Explicit support for the following functions (but not limited to) is out of scope of this documentation:
L16: -
L17: Accounting
L18: -
L19: Invoice verification against a contract or purchase order
L20: -
L21: Payment
L22: -
L23: Auditing
L24: -
L25: Inventory management
L26: -
L27: Delivery processes
L28: -
L29: Customs clearance
L30: -
L31: Marketing
L32: -
L33: Reporting
L34: 6.1
L35: Auditing
L36: The companies audit themselves as means of internal control or they may be audited by external parties as
L37: part of a legal obligation. Accounting is a regular, ongoing process whereas an audit is a separate review
L38: process to ensure that the accounting has been carried out correctly. The auditing process places certain
L39: information requirements on an invoice. These requirements are mainly related to enabling verification of
L40: authenticity and integrity of the accounting transaction.
L41: The invoices support the auditing process by providing sufficient information for:
L42: -
L43: identification of the relevant Customer and Supplier
L44: -
L45: identification of the products and services traded, including description, value and quantity
L46: -
L47: information for connecting the invoice to its payment
L48: -
L49: information for connecting the invoice to relevant documents such as a contract and a purchase
L50: order
L51: 6.2
L52: VAT Reporting
L53: The invoice is used to carry VAT related information from the Taxpayer to ZATCA to enable invoice clearing
L54: and reporting. An invoice should contain sufficient information to enable the Customer and any auditor to
L55: determine whether the invoice is correct from a VAT point of view.
L56: The invoice shall allow the determination of the VAT regime, the calculation and description of the tax, in
L57: accordance with VAT law and subsequent amendments.
```

### Page 11

```text
L1: Version 1.2
L2: 11 / 72
L3: 6.3
L4: Invoice business requirements
L5: The table below represents high level business requirements based on a subset of the business requirements
L6: from the EN 16931 standard.
L7: Function
L8: ID
L9: Requirement (depending, as applicable, on the respective business case)
L10: VAT reporting
L11: R-KSA-01
L12: Fields required for Tax Invoice fields resulting from VAT Law
L13: R-KSA-02
L14: Fields required for Simplified Tax Invoice fields resulting from VAT Law
L15: R-KSA-03
L16: Fields required for Credit and Debit Note fields resulting from VAT Law
L17: R-KSA-04
L18: information on the date the VAT is liable at document level
L19: R-KSA-05
L20: the necessary elements for national legal VAT requirements that apply for
L21: invoices issued to national and foreign Buyers, such as the legal registration
L22: status of the Seller
L23: R-KSA-06
L24: information to support the following VAT use cases:
L25: -
L26: Invoices for supplies for which VAT is charged
L27: -
L28: Invoices for supplies for which VAT is not charged (exempt supplies,
L29: Zero rated Supplies, out of scope supplies)
L30: -
L31: Invoices for several supplies which part of them are taxable and part
L32: of them are not, so VAT to be considered at line level
L33: R-KSA-07
L34: the total VAT amount at document level
L35: R-KSA-08
L36: total taxable amount per VAT rate at document level
L37: R-KSA-09
L38: any additional information required to support the exemption evidence in
L39: case VAT is not charged based on an exemption reason at document and at
L40: invoice line level
L41: R-KSA-10
L42: the VAT registration number of the Seller and the Buyer
L43: R-KSA-11
L44: the official address of the Seller and the Buyer
L45: R-KSA-12
L46: the invoice currency and the VAT accounting currency at document level if
L47: different from the invoice currency
L48: R-KSA-13
L49: codes for exemption reasons at document and invoice line level
L50: Auditing
L51: R-KSA-14
L52: sufficient information to support the auditing process with regard to:
L53: -
L54: Identification of the invoice
L55: -
L56: Identification of the invoice issue date
L57: -
L58: Identification of the products and services traded, including their
L59: description, value and quantity
L60: -
L61: Information for relating the invoice to its settlement
L62: -
L63: Information for relating the invoice to relevant documents such as a
L64: contract, a purchase order
L65: R-KSA-15
L66: identification of the parties that fulfil the following roles at the invoice level,
L67: including their legal name and address and other identification
L68: documentation:
L69: -
L70: the Seller (including the Supplier’s trade name)
L71: -
L72: the Buyer
```

### Page 12

```text
L1: Version 1.2
L2: 12 / 72
L3: 7 Semantic data types
L4: 7.1
L5: Introduction
L6: Semantic data types are used to bridge the gap between the semantic concepts expressed by the information elements defined in the semantic model from EN 16931 and
L7: the technical implementation. The semantic data types define the allowed value domain for the content, and any additional information components (attributes) needed
L8: in order to ensure its precise interpretation.
L9: 7.2
L10: Primitive types
L11: Semantic data type content may be of the following primitive types. These primitive types were taken from ISO 15000-5:2014, Annex A.
L12: Primitive type
L13: Definition
L14: Binary
L15: A set of finite-length sequences of binary digits.
L16: Date
L17: Time point representing a calendar day on a time scale consisting of an origin and a succession of calendar ISO 8601:2004.
L18: Decimal
L19: A subset of the real numbers, which can be represented by decimal numerals.
L20: String
L21: A finite sequence of characters.
L22: 7.3
L23: Semantic data types
L24: The different semantic data types are described in the tables below, where various features such as attributes, format, and decimals as well as the basic type are defined
L25: for each semantic data type. They are based on ISO 15000-5:2014.
L26: When used in an instance of an invoice, each data element will contain data. In the below tables this is identified as the “content”. Whenever a business term is used this
L27: term shall always have content and therefore the content is always mandatory.
L28: All decimal types will need to be in Arabic numerals (The following numerals: 1234567890). For visual invoices, an additional set of numerals in Indu-Arabic (٠٩٨٧٦٥٤٣٢١)
L29: can be used.
L30: No. Business
L31: term
L32: Definition
L33: Restriction
L34: Component
L35: Use
L36: Primitive
L37: type
L38: Example
L39: 1.  Amount
L40: An amount states a numerical monetary
L41: value. The currency of the amount is
L42: defined as a separate business term.
L43: Amount is floating up to two
L44: fraction digits.
L45: Content
L46: Mandatory
L47: Decimal
L48: 10000.25
L49: 2.  Unit price
L50: amount
L51: A unit price amount states a numerical
L52: monetary amount value for data
L53: Unit price amount does not set
L54: restrictions on number of
L55: Content
L56: Mandatory
L57: Decimal
L58: 10000.1234
```

### Page 13

```text
L1: Version 1.2
L2: 13 / 72
L3: elements that contain item prices that
L4: may be multiplied by item quantities.
L5: The currency of the amount is defined
L6: as a separate business term.
L7: decimals, as contrast to the
L8: Amount type
L9: 3.  Percentage
L10: Percentages are given as fractions of a
L11: hundred (per cent) e.g. the value 34.78
L12: % in percentage terms is given as 34.78.
L13: No restriction on number of
L14: decimals for percentages.
L15: Content
L16: Mandatory
L17: Decimal
L18: 34.7812
L19: 4.  Quantity
L20: Quantities are used to state a number
L21: of units such as for items. The code for
L22: the Unit of Measure is defined as a
L23: separate business term.
L24: No restriction on number of
L25: decimals for quantities.
L26: Content
L27: Mandatory
L28: Decimal
L29: 10000.1234
L30: 5.  Code
L31: Codes are used to specify allowed
L32: values in elements as well as for lists of
L33: options. “Code” is different from
L34: “Identifier” in that allowed values have
L35: standardized meanings that can be
L36: known by the recipient.
L37: Codes shall be entered exactly as
L38: shown in the selected code list of
L39: the applicable syntax.
L40: Content
L41: Mandatory
L42: String
L43: Abc123
L44: 6.  Identifier
L45: Identifiers (IDs) are keys that are issued
L46: by the sender or recipient of a
L47: document or by a third party.
L48: The use of the attributes is
L49: specified for each information
L50: element.
L51: Content
L52: Mandatory
L53: String
L54: Abc:123:-DEF
L55: Scheme
L56: identifier
L57: Conditional
L58: String
L59: GLN
L60: Scheme
L61: version
L62: identifier
L63: Conditional
L64: String
L65: 1.0
L66: 7.  Date
L67: Dates shall be in accordance to the
L68: “Calendar date complete
L69: representation” as specified by ISO
L70: 8601:2004, format YYYY-MM-DD.
L71: Dates shall not include timezone
L72: information.
L73: Content
L74: Mandatory
L75: Date
L76: 2017-12-01
L77: 8.  Document
L78: reference
L79: Document Reference Types are
L80: identifiers that were assigned to a
L81: document or document line by the
L82: Buyer, the Supplier or by a third party.
L83: -
L84: Content
L85: Mandatory
L86: String
L87: abc:123-DEF
```

### Page 14

```text
L1: Version 1.2
L2: 14 / 72
L3: 9.  Text
L4: Text is the actual wording of anything
L5: written or printed. Line breaks in the
L6: text may be present, and any line breaks
L7: should be preserved and respected by
L8: the receiver’s system.
L9: -
L10: Content
L11: Mandatory
L12: String
L13: 5% allowance
L14: when paid within
L15: 30 days
L16: 10.  Time
L17: The type time represents a time of day
L18: in the format HH:mm:ss where HH
L19: represents the hour, mm the minutes,
L20: and ss the seconds. An unlimited
L21: number of additional digits can be used
L22: to increase the precision of fractional
L23: seconds if desired. The time is based on
L24: a 24-hour time period, so hours should
L25: be represented as 00 through 24. Either
L26: of the values 00:00:00 or 24:00:00 can
L27: be used to represent midnight.
L28: Times shall not include time zone
L29: information if the time is local in
L30: the KSA.
L31: Alternatively, UTC time zone may
L32: be used by appending the suffix Z
L33: (Zulu time) at the end of the time
L34: stamp value.
L35: Content
L36: Mandatory
L37: Time
L38: 20:54:17
L39: Or
L40: 20:54:17Z
L41: 7.4
L42: The semantic model - UBL syntax
L43: The semantic model and business term (BT) definitions are defined in the accompanying spreadsheet KSA_eInvoicing_Data_Dictionary.
L44: In this file, the ordering of the business terms is as per the UBL XML invoice order.
L45: 8 Value added tax (VAT)
L46: 8.1
L47: Introduction
L48: This chapter describes the different VAT information that can be provided in an electronic invoice.
L49: Please also see VAT category codes for details on the VAT category code list, and Calculation of VAT for detailed explanation and example on how to perform the
L50: calculations for VAT Breakdown.
```

### Page 15

```text
L1: Version 1.2
L2: 15 / 72
L3: 8.2
L4: Line VAT information
L5: Each invoice line shall have the invoiced item VAT category code (BT-151), and for all VAT categories except "Not subject to VAT" (O), the VAT rate shall be provided.
L6: 8.3
L7: Document level allowance and/or charge
L8: Each document level allowance and/or charge must have the Document level allowance and/or charge VAT category code (BT-95 and/or BT-102), and for all VAT
L9: categories the VAT rate shall be provided.
L10: 8.4
L11: VAT Breakdown
L12: One VAT Breakdown shall be provided for each distinct combination of VAT category code and VAT rate found in either the line VAT information or the Document level
L13: allowance and/or charge. For some VAT categories, the VAT rate shall be zero, and hence the rate is not needed in order to group the VAT Breakdown for these.
L14: Please note that for the VAT rate, only significant decimals should be considered, i.e any difference in trailing zeros should not result in different VAT breakdowns.
L15: Example
L16: Invoice line 1 has category code = S and VAT rate = 15
L17: Invoice line 2 has category code = S and VAT rate = 15.00
L18: This should result in only one VAT Breakdown.
L19: 8.5
L20: Invoice total VAT amount
L21: The invoice total VAT amount (BT-110) is the sum of all VAT Category VAT amounts (BT-117).
```

### Page 16

```text
L1: Version 1.2
L2: 16 / 72
L3: 9 Calculation
L4: 9.1
L5: Introduction
L6: The calculations reflect the following:
L7: ● Invoice totals may be in any currency,
L8: ● Tax totals must be in SAR,
L9: ● The invoice totals include separate sums of invoice line items and discounts (allowances).).
L10: 9.2
L11: Calculation on invoice totals
L12: Business
L13: term id
L14: Term name
L15: UBL tag
L16: Calculation formula
L17: Calculation formula based on UBL tags
L18: BT-106
L19: Sum of invoice line
L20: net amount
L21: cac:LegalMonetaryTotal
L22: /cbc:LineExtensionAmount
L23: ∑(BT-131: Invoice line net amount)
L24: ∑(cac:InvoiceLine/cbc:LineExtensionAmount)
L25: BT-107
L26: Sum of allowances
L27: on document level
L28: cac:LegalMonetaryTotal/cbc:A
L29: llowanceTotalAmount
L30: ∑(BT-92: Document level allowance amount)
L31: ∑(cac:AllowanceCharge[ChargeIndicator='false']/cb
L32: c:Amount)
L33: BT-108
L34: Sum of charges on
L35: document level
L36: cac:LegalMonetaryTotal/cbc:C
L37: hargeTotalAmount
L38: ∑(BT-99: Document level charge amount)
L39: ∑(cac:AllowanceCharge[ChargeIndicator='true']/cb
L40: c:Amount)
L41: BT-110
L42: Invoice total VAT
L43: amount
L44: cac:TaxTotal/cbc:TaxAmount
L45: ∑(BT-117: VAT category tax amount)
L46: ∑(cac:InvoiceLine/cac:TaxTotal/cac:TaxSubtotal/cb
L47: c:TaxAmount)
L48: BT-111
L49: Invoice total VAT
L50: amount in
L51: accounting
L52: currency
L53: cac:TaxTotal/cbc:TaxAmount
L54: -
L55: -
L56: BT-112
L57: Invoice total
L58: amount with VAT
L59: cac:LegalMonetaryTotal
L60: /cbc:TaxInclusiveAmount
L61: BT-109: Invoice total amount without VAT
L62: + BT-110: Invoice total VAT amount
L63: cac:LegalMonetaryTotal/cbc:TaxExclusiveAmount
L64: + cac:TaxTotal/cbc:TaxAmount
L65: BT-113
L66: Pre-Paid amount
L67: (Advance Received)
L68: cac:LegalMonetaryTotal
L69: /cbc:PrepaidAmount
L70: -
L71: -
L72: BT-114
L73: Rounding Amount
L74: cac:LegalMonetaryTotal/cbc:P
L75: ayableRoundingAmount
L76: -
L77: -
L78: BT-115
L79: Amount due for
L80: payment
L81: cac:LegalMonetaryTotal
L82: /cbc:PayableAmount
L83: BT-112: Invoice total amount with VAT
L84: - BT-113: Pre-Paid amount + BT-114:
L85: Rounding Amount
L86: cac:LegalMonetaryTotal/cbc:TaxInclusiveAmount
L87: - cac:LegalMonetaryTotal /cbc:PrepaidAmount +
L88: cac:LegalMonetaryTotal/cbc:PayableRoundingAmo
L89: unt
```

### Page 17

```text
L1: Version 1.2
L2: 17 / 72
L3: 9.3
L4: Calculation on invoice line level
L5: Business
L6: term id
L7: Term
L8: name
L9: Details
L10: Calculation formula
L11: UBL example
L12: BT-146
L13: Item net
L14: price
L15: If the gross price and
L16: the discount exist,
L17: the Item net price
L18: has to be equal with
L19: the item gross price
L20: less the item price
L21: discount.
L22: Item net price (BT-146) = Item
L23: gross price (BT-148) − Item price
L24: discount (BT-147)
L25: UBL example of invoice line net price with amount discount
L26: <cac:Price>
L27: <cbc:PriceAmount currencyID="SAR">450</cbc:PriceAmount> (BT-146)
L28: <cbc:BaseQuantity unitCode="PCE">1</cbc:BaseQuantity>
L29: <cac:AllowanceCharge>
L30: <cbc:ChargeIndicator>false</cbc:ChargeIndicator>
L31: <cbc:Amount currencyID="SAR">50</cbc:Amount> (BT-147)
L32: <cbc:BaseAmount currencyID="SAR">500</cbc:BaseAmount> (BT-148)
L33: </cac:AllowanceCharge>
L34: </cac:Price>
L35: BT-131
L36: Invoice
L37: line net
L38: amount
L39: The invoice line net
L40: amount without
L41: VAT, and inclusive of
L42: line level allowance.
L43: Item line net amount (BT-131) =
L44: ((Item net price (BT-146) ÷ Item
L45: price base quantity (BT-149)) ×
L46: (Invoiced Quantity (BT-129)) −
L47: Invoice line allowance amount (BT-
L48: 136) + Invoice line charge amount
L49: (BT-141)
L50: As the line net amount must
L51: be rounded to two decimals,
L52: please note that the different parts
L53: of the calculation must be rounded
L54: separately.
L55: The result of Item line net amount
L56: = ((Item net price (BT-146) ÷ Item
L57: price base quantity (BT-149)) ×
L58: (Invoiced Quantity (BT-129)) must
L59: be rounded to two decimals, and
L60: UBL example of invoice line net amount with no line allowance (discount) and
L61: charge
L62: <cbc:InvoicedQuantity unitCode="PCE">10</cbc:InvoicedQuantity> (BT-129)
L63: <cbc:LineExtensionAmount currencyID="SAR">2000.00</cbc:LineExtensionAmount>
L64: (BT-131)
L65: <!-- Code omitted for clarity-->
L66: <cac:Price>
L67: <cbc:PriceAmount currencyID="SAR">400</cbc:PriceAmount> (BT-146)
L68: <cbc:BaseQuantity unitCode="PCE">2</cbc:BaseQuantity> (BT-149)
L69: UBL example of invoice line net amount with line allowance (discount) and line
L70: charge
L71: <cbc:InvoicedQuantity unitCode="PCE">10</cbc:InvoicedQuantity> BT-129)
L72: <cbc:LineExtensionAmount currencyID="SAR">925.00</cbc:LineExtensionAmount>
L73: (BT-131)
L74: <!-- Code omitted for clarity-->
L75: <!—XML tags for Allowance (Discount)-->
L76: <cac:AllowanceCharge>
L77: <cbc:ChargeIndicator>false</cbc:ChargeIndicator>
L78: <cbc:AllowanceChargeReasonCode>95</cbc:AllowanceChargeReasonCode>
L79: !
```

### Page 18

```text
L1: Version 1.2
L2: 18 / 72
L3: the allowance/charge amount are
L4: also rounded separately.
L5: <cbc:AllowanceChargeReason>Discount</cbc:AllowanceChargeReason>
L6: <cbc:Amount currencyID="SAR">100.00</cbc:Amount> (BT-136)
L7: </cac:AllowanceCharge>
L8: <!—XML tags for Charges-->
L9: <cac:AllowanceCharge>
L10: <cbc:ChargeIndicator>true</cbc:ChargeIndicator>
L11: <cbc:AllowanceChargeReasonCode>CG</cbc:AllowanceChargeReasonCode>
L12: <cbc:AllowanceChargeReason>Cleaning</cbc:AllowanceChargeReason>
L13: <cbc:Amount currencyID="SAR">25.00</cbc:Amount> (BT-141)
L14: </cac:AllowanceCharge>
L15: <!-- Code omitted for clarity-->
L16: <cac:Price>
L17: <cbc:PriceAmount currencyID="SAR">100</cbc:PriceAmount> (BT-146)
L18: <cbc:BaseQuantity unitCode="PCE">1</cbc:BaseQuantity> (BT-149)
L19: </cac:Price>
L20: 9.4
L21: Calculation of allowance/charge amount
L22: The allowance and the charge on the document and the line level consist of elements carrying information on the allowance/charge base amount and the
L23: allowance/charge percentage. These are, if present in the invoice instance, used for calculating the allowance/charge amount.
L24: An invoice can contain the allowance/charge amount without the base amount and the associated percentage.
L25: If the base amount is present, the percentage shall also be present, and if the percentage is present, the base amount shall also be present, and the calculation of the
L26: amount shall be:
L27: Amount = Base amount × (Percentage ÷ 100)
L28: Use case
L29: UBL sample
L30: Calculation formula elements
```

### Page 19

```text
L1: Version 1.2
L2: 19 / 72
L3: UBL example of calculations of
L4: allowances and charges where base
L5: amount and percentage exist
L6: <cac:AllowanceCharge>
L7: <cbc:ChargeIndicator>false/true</cbc:ChargeIndicator>
L8: <cbc:AllowanceChargeReasonCode>95/CG</cbc:AllowanceChargeReasonCode>
L9: <cbc:AllowanceChargeReason>Discount/Cleaning</cbc:AllowanceChargeReason>
L10: <cbc:MultiplierFactorNumeric>10</cbc:MultiplierFactorNumeric> (2)
L11: <cbc:Amount currencyID="SAR">200</cbc:Amount> (3)
L12: <cbc:BaseAmount currencyID="SAR">2000</cbc:BaseAmount> (1)
L13: <cac:TaxCategory>
L14: <cbc:ID>S</cbc:ID>
L15: <cbc:Percent>15</cbc:Percent>
L16: <cac:TaxScheme>
L17: <cbc:ID>VAT</cbc:ID>
L18: </cac:TaxScheme>
L19: </cac:TaxCategory>
L20: </cac:AllowanceCharge>
L21: (1) Base amount, to be used with the
L22: percentage to calculate the amount
L23: (2) Allowance/Charge percentage
L24: (3) Amount = Base amount x
L25: (Percentage ÷ 100)
L26: UBL example of calculations of
L27: allowances and charges where base
L28: amount and percentage does not
L29: exist
L30: <cac:AllowanceCharge>
L31: <cbc:ChargeIndicator>false/true</cbc:ChargeIndicator>
L32: <cbc:AllowanceChargeReasonCode>95/CG</cbc:AllowanceChargeReasonCode>
L33: <cbc:AllowanceChargeReason>Discount/Cleaning</cbc:AllowanceChargeReason>
L34: <cbc:Amount currencyID="SAR">200</cbc:Amount> (1)
L35: <cac:TaxCategory>
L36: <cbc:ID>S</cbc:ID>
L37: <cbc:Percent>15</cbc:Percent>
L38: <cac:TaxScheme>
L39: <cbc:ID>VAT</cbc:ID>
L40: </cac:TaxScheme>
L41: </cac:TaxCategory>
L42: </cac:AllowanceCharge>
L43: (1) Amount of allowance/charge
L44: without calculations based on base
L45: amount and percentage
```

### Page 20

```text
L1: Version 1.2
L2: 20 / 72
L3: 9.5
L4: Calculation of prepayment amount
L5: The prepayment amount refers to an advance payment made by a buyer to a seller before the delivery of goods or services. This type of payment is typically made to
L6: secure the delivery of goods or services and to show the buyer's commitment to the transaction. An invoice representing the prepayment must use the invoice type code
L7: as ‘386’.
L8: Where the prepayment amount is adjusted in an invoice, the amount of prepayment provided must adhere to the below calculation:
L9: Pre-Paid amount (BT-113) = ∑(Prepayment VAT category Taxable Amount (KSA-31)) + ∑ (Prepayment VAT Category Tax Amount (KSA-32))
L10: In addition, where the prepayment amount is adjusted in an invoice, document references related to prepayment invoice(s) must be provided in the additional invoice
L11: line(s) with values of principle supplies being 0 (zero) for that invoice line(s).
L12: • Prepayment ID (KSA-26) – Sequential invoice number (BT-1) of the prepayment invoice(s)
L13: • Prepayment Issue Date (KSA-28) – Issue date (BT-2) of the prepayment invoice(s)
L14: • Prepayment Issue Time (KSA-29) – Issue time (KSA-25) of the prepayment invoice(s)
L15: • Prepayment Document Type Code (KSA-30) – Invoice type code (BT-3) must be 386
L16: Use case
L17: UBL sample
L18: Calculation formula elements
L19: UBL example of
L20: adjustment of the
L21: prepayment
L22: amount from the
L23: final invoice
L24: amount.
L25: <!--Adjustment of prepayment amount-->
L26: <cac:LegalMonetaryTotal>
L27: <cbc:LineExtensionAmount currencyID="SAR">200</cbc:LineExtensionAmount>
L28: <cbc:TaxExclusiveAmount currencyID="SAR">200</cbc:TaxExclusiveAmount>
L29: <cbc:TaxInclusiveAmount currencyID="SAR">230</cbc:TaxInclusiveAmount>
L30: <cbc:PrepaidAmount currencyID="SAR">100</cbc:PrepaidAmount> (1)
L31: <cbc:PayableAmount currencyID="SAR">130</cbc:PayableAmount>
L32: </cac:LegalMonetaryTotal>
L33: <!--Additional invoice line for prepayment amount adjustment-->
L34: <cac:InvoiceLine>
L35: <cbc:ID>2</cbc:ID>
L36: <cbc:InvoicedQuantity unitCode="PCE">0.00</cbc:InvoicedQuantity>
L37: <cbc:LineExtensionAmount currencyID="SAR">0.00</cbc:LineExtensionAmount> (10)
L38: <!-- document reference of the prepayment invoice-->
L39: (1) Adjustment of Prepayment
L40: Amount i.e. the sum total of
L41: the amount provided in (6)
L42: and the amount provided in
L43: (7)
L44: (2) Prepayment ID (KSA-26) i.e.
L45: Invoice number of the
L46: prepayment invoice
L47: (3) Prepayment Issue Date (KSA-
L48: 28) i.e. issue date of the
L49: prepayment invoice
L50: (4) Prepayment Issue Time (KSA-
L51: 29) i.e. issue time of the
L52: prepayment invoice
```

### Page 21

```text
L1: Version 1.2
L2: 21 / 72
L3: <cac:DocumentReference>
L4: <cbc:ID>46531</cbc:ID> (2)
L5: <cbc:IssueDate>2021-07-31</cbc:IssueDate> (3)
L6: <cbc:IssueTime>12:28:17</cbc:IssueTime> (4)
L7: <cbc:DocumentTypeCode>386</cbc:DocumentTypeCode> (5)
L8: </cac:DocumentReference>
L9: <cac:TaxTotal>
L10: <cbc:TaxAmount currencyID="SAR">0.00</cbc:TaxAmount> (10)
L11: <cbc:RoundingAmount currencyID="SAR">0.00</cbc:RoundingAmount> (10)
L12: <!-- breakdown of the prepayment amount -->
L13: <cac:TaxSubtotal>
L14: <cbc:TaxableAmount currencyID="SAR">86.96</cbc:TaxableAmount> (6)
L15: <cbc:TaxAmount currencyID="SAR">13.04</cbc:TaxAmount> (7)
L16: <cac:TaxCategory>
L17: <cbc:ID>S</cbc:ID> (8)
L18: <cbc:Percent>15.00</cbc:Percent> (9)
L19: <cac:TaxScheme>
L20: <cbc:ID>VAT</cbc:ID>
L21: </cac:TaxScheme>
L22: </cac:TaxCategory>
L23: </cac:TaxSubtotal>
L24: </cac:TaxTotal>
L25: <cac:Item>
L26: <cbc:Name>Prepayment adjustment</cbc:Name>
L27: <cac:ClassifiedTaxCategory>
L28: <cbc:ID>S</cbc:ID>
L29: <cbc:Percent>15</cbc:Percent>
L30: <cac:TaxScheme>
L31: <cbc:ID>VAT</cbc:ID>
L32: </cac:TaxScheme>
L33: </cac:ClassifiedTaxCategory>
L34: </cac:Item>
L35: <cac:Price>
L36: <cbc:PriceAmount currencyID="SAR">0.00</cbc:PriceAmount> (10)
L37: </cac:Price>
L38: </cac:InvoiceLine>
L39: (5) Prepayment Document Type
L40: Code (KSA-30) i.e. invoice type
L41: code of the prepayment
L42: invoice. The value must be
L43: ‘386’
L44: (6) Prepayment VAT category
L45: Taxable Amount (KSA-31) for
L46: category S and rate = 15%
L47: (7) Prepayment VAT Category Tax
L48: Amount (KSA-32) =
L49: Prepayment VAT category
L50: Taxable amount (KSA-31) ×
L51: (VAT rate ÷ 100)
L52: (8) Prepayment VAT category
L53: code (KSA-33) i.e. the VAT
L54: category code of the
L55: prepayment invoice
L56: (9) Prepayment VAT rate (KSA-34)
L57: i.e. the VAT rate of the
L58: Prepayment VAT category
L59: code
L60: (10) Item net price (BT-146), Item
L61: line net amount (BT-131), line
L62: VAT amount (KSA-11) and line
L63: amount with VAT (KSA-12) for
L64: the additional invoice line with
L65: document reference must be 0
L66: (Zero).
```

### Page 22

```text
L1: Version 1.2
L2: 22 / 72
L3: UBL example of
L4: adjustment of
L5: multiple
L6: prepayment
L7: amounts from the
L8: final invoice
L9: amount.
L10: <!--Adjustment of prepayment amount-->
L11: <cac:LegalMonetaryTotal>
L12: <cbc:LineExtensionAmount currencyID="SAR">200</cbc:LineExtensionAmount>
L13: <cbc:TaxExclusiveAmount currencyID="SAR">200</cbc:TaxExclusiveAmount>
L14: <cbc:TaxInclusiveAmount currencyID="SAR">230</cbc:TaxInclusiveAmount>
L15: <cbc:PrepaidAmount currencyID="SAR">104</cbc:PrepaidAmount> (1)
L16: <cbc:PayableAmount currencyID="SAR">126</cbc:PayableAmount>
L17: </cac:LegalMonetaryTotal>
L18: <!--Additional invoice line # 2 for prepayment amount adjustment-->
L19: <cac:InvoiceLine>
L20: <cbc:ID>2</cbc:ID>
L21: <cbc:InvoicedQuantity unitCode="PCE">0.00</cbc:InvoicedQuantity>
L22: <cbc:LineExtensionAmount currencyID="SAR">0.00</cbc:LineExtensionAmount> (10)
L23: <!-- document reference of the prepayment invoice-->
L24: <cac:DocumentReference>
L25: <cbc:ID>46531</cbc:ID> (2)
L26: <cbc:IssueDate>2021-07-31</cbc:IssueDate> (3)
L27: <cbc:IssueTime>12:28:17</cbc:IssueTime> (4)
L28: <cbc:DocumentTypeCode>386</cbc:DocumentTypeCode> (5)
L29: </cac:DocumentReference>
L30: <cac:TaxTotal>
L31: <cbc:TaxAmount currencyID="SAR">0.00</cbc:TaxAmount> (10)
L32: <cbc:RoundingAmount currencyID="SAR">0.00</cbc:RoundingAmount> (10)
L33: <!-- breakdown of the prepayment amount -->
L34: <cac:TaxSubtotal>
L35: <cbc:TaxableAmount currencyID="SAR">40.00</cbc:TaxableAmount> (6)
L36: <cbc:TaxAmount currencyID="SAR">0.00</cbc:TaxAmount> (7)
L37: <cac:TaxCategory>
L38: <cbc:ID>E</cbc:ID> (8)
L39: <cbc:Percent>0.00</cbc:Percent> (9)
L40: <cac:TaxScheme>
L41: <cbc:ID>VAT</cbc:ID>
L42: </cac:TaxScheme>
L43: </cac:TaxCategory>
L44: </cac:TaxSubtotal>
L45: </cac:TaxTotal>
L46: (1) Adjustment of Prepayment
L47: Amount i.e. the sum total of
L48: the amounts provided in (6)
L49: and the amounts provided in
L50: (7)
L51: (2) Prepayment ID (KSA-26) i.e.
L52: Invoice number of the
L53: prepayment invoices
L54: (3) Prepayment Issue Date (KSA-
L55: 28) i.e. issue date of the
L56: prepayment invoices
L57: (4) Prepayment Issue Time (KSA-
L58: 29) i.e. issue time of the
L59: prepayment invoices
L60: (5) Prepayment Document Type
L61: Code (KSA-30) i.e. invoice type
L62: code of the prepayment
L63: invoices. The value must be
L64: ‘386’
L65: (6) Prepayment VAT category
L66: Taxable Amount (KSA-31) for
L67: prepayment VAT Category
L68: code (KSA-33) and
L69: prepayment VAT Rate (KSA-
L70: 34)
L71: (7) Prepayment VAT Category Tax
L72: Amount (KSA-32) =
L73: Prepayment VAT category
L74: Taxable amount (KSA-31) ×
L75: (VAT rate ÷ 100)
L76: (8) Prepayment VAT category
L77: code (KSA-33) i.e. the VAT
L78: category code of the
L79: prepayment invoices
L80: (9) Prepayment VAT rate (KSA-34)
L81: i.e. the VAT rates of the
```

### Page 23

```text
L1: Version 1.2
L2: 23 / 72
L3: <cac:Item>
L4: <cbc:Name>Prepayment adjustment</cbc:Name>
L5: <cac:ClassifiedTaxCategory>
L6: <cbc:ID>E</cbc:ID>
L7: <cbc:Percent>0.00</cbc:Percent>
L8: <cac:TaxScheme>
L9: <cbc:ID>VAT</cbc:ID>
L10: </cac:TaxScheme>
L11: </cac:ClassifiedTaxCategory>
L12: </cac:Item>
L13: <cac:Price>
L14: <cbc:PriceAmount currencyID="SAR">0.00</cbc:PriceAmount> (10)
L15: </cac:Price>
L16: </cac:InvoiceLine>
L17: <!--Additional invoice line # 3 for prepayment amount adjustment-->
L18: <cac:InvoiceLine>
L19: <cbc:ID>3</cbc:ID>
L20: <cbc:InvoicedQuantity unitCode="PCE">0.00</cbc:InvoicedQuantity>
L21: <cbc:LineExtensionAmount currencyID="SAR">0.00</cbc:LineExtensionAmount> (10)
L22: <!-- document reference of the prepayment invoice-->
L23: <cac:DocumentReference>
L24: <cbc:ID>465334341</cbc:ID> (2)
L25: <cbc:IssueDate>2022-07-31</cbc:IssueDate> (3)
L26: <cbc:IssueTime>12:29:17</cbc:IssueTime> (4)
L27: <cbc:DocumentTypeCode>386</cbc:DocumentTypeCode> (5)
L28: </cac:DocumentReference>
L29: <cac:DocumentReference>
L30: <cbc:ID>765334</cbc:ID> (2)
L31: <cbc:IssueDate>2020-07-31</cbc:IssueDate> (3)
L32: <cbc:IssueTime>12:22:17</cbc:IssueTime> (4)
L33: <cbc:DocumentTypeCode>386</cbc:DocumentTypeCode> (5)
L34: </cac:DocumentReference>
L35: <cac:TaxTotal>
L36: <cbc:TaxAmount currencyID="SAR">0.00</cbc:TaxAmount> (10)
L37: <cbc:RoundingAmount currencyID="SAR">0.00</cbc:RoundingAmount> (10)
L38: <!-- breakdown of the prepayment amount -->
L39: Prepayment VAT category
L40: code
L41: (10) Item net price (BT-146), Item
L42: line net amount (BT-131), line
L43: VAT amount (KSA-11) and line
L44: amount with VAT (KSA-12) for
L45: the additional invoice line with
L46: document reference must be 0
L47: (Zero)
L48: (11) Prepayment VAT rate (KSA-34)
L49: for the prepayment invoice
L50: issued with different VAT rate
L51: (i.e. before the VAT rate was
L52: changed)
```

### Page 24

```text
L1: Version 1.2
L2: 24 / 72
L3: <cac:TaxSubtotal>
L4: <cbc:TaxableAmount currencyID="SAR">10.00</cbc:TaxableAmount> (6)
L5: <cbc:TaxAmount currencyID="SAR">1.50</cbc:TaxAmount> (7)
L6: <cac:TaxCategory>
L7: <cbc:ID>S</cbc:ID> (8)
L8: <cbc:Percent>15.00</cbc:Percent> (9)
L9: <cac:TaxScheme>
L10: <cbc:ID>VAT</cbc:ID>
L11: </cac:TaxScheme>
L12: </cac:TaxCategory>
L13: </cac:TaxSubtotal>
L14: </cac:TaxTotal>
L15: <cac:Item>
L16: <cbc:Name>Prepayment adjustment</cbc:Name>
L17: <cac:ClassifiedTaxCategory>
L18: <cbc:ID>S</cbc:ID>
L19: <cbc:Percent>15.00</cbc:Percent>
L20: <cac:TaxScheme>
L21: <cbc:ID>VAT</cbc:ID>
L22: </cac:TaxScheme>
L23: </cac:ClassifiedTaxCategory>
L24: </cac:Item>
L25: <cac:Price>
L26: <cbc:PriceAmount currencyID="SAR">0.00</cbc:PriceAmount> (10)
L27: </cac:Price>
L28: </cac:InvoiceLine>
L29: <!--Additional invoice line # 4 for prepayment amount adjustment-->
L30: <cac:InvoiceLine>
L31: <cbc:ID>4</cbc:ID>
L32: <cbc:InvoicedQuantity unitCode="PCE">0.00</cbc:InvoicedQuantity>
L33: <cbc:LineExtensionAmount currencyID="SAR">0.00</cbc:LineExtensionAmount> (10)
L34: <!-- document reference of the prepayment invoice-->
L35: <cac:DocumentReference>
L36: <cbc:ID>86531</cbc:ID> (2)
L37: <cbc:IssueDate>2019-02-31</cbc:IssueDate> (3)
L38: <cbc:IssueTime>12:29:37</cbc:IssueTime> (4)
```

### Page 25

```text
L1: Version 1.2
L2: 25 / 72
L3: <cbc:DocumentTypeCode>386</cbc:DocumentTypeCode> (5)
L4: </cac:DocumentReference>
L5: <cac:TaxTotal>
L6: <cbc:TaxAmount currencyID="SAR">0.00</cbc:TaxAmount> (10)
L7: <cbc:RoundingAmount currencyID="SAR">0.00</cbc:RoundingAmount> (10)
L8: <!-- breakdown of the prepayment amount -->
L9: <cac:TaxSubtotal>
L10: <cbc:TaxableAmount currencyID="SAR">50.00</cbc:TaxableAmount> (6)
L11: <cbc:TaxAmount currencyID="SAR">2.5</cbc:TaxAmount> (7)
L12: <cac:TaxCategory>
L13: <cbc:ID>S</cbc:ID> (8)
L14: <cbc:Percent>5.00</cbc:Percent> (11)
L15: <cac:TaxScheme>
L16: <cbc:ID>VAT</cbc:ID>
L17: </cac:TaxScheme>
L18: </cac:TaxCategory>
L19: </cac:TaxSubtotal>
L20: </cac:TaxTotal>
L21: <cac:Item>
L22: <cbc:Name>Prepayment adjustment</cbc:Name>
L23: <cac:ClassifiedTaxCategory>
L24: <cbc:ID>S</cbc:ID>
L25: <cbc:Percent>5.00</cbc:Percent>
L26: <cac:TaxScheme>
L27: <cbc:ID>VAT</cbc:ID>
L28: </cac:TaxScheme>
L29: </cac:ClassifiedTaxCategory>
L30: </cac:Item>
L31: <cac:Price>
L32: <cbc:PriceAmount currencyID="SAR">0.00</cbc:PriceAmount> (10)
L33: </cac:Price>
L34: </cac:InvoiceLine>
```

### Page 26

```text
L1: Version 1.2
L2: 26 / 72
L3: 9.6
L4: Calculation of VAT
L5: One VAT Breakdown shall be provided for each distinct combination of VAT category code and VAT rate found in either the line VAT information or the document level
L6: allowance or the document level charge.
L7: For each distinct combination of VAT category code and VAT rate the calculations are:
L8: VAT category taxable amount (BT-116) = ∑(Invoice line net amounts (BT-131)) + Document level charge amount (BT-99) − Document level allowance amount (BT-92)
L9: VAT category tax amount (BT-117) = VAT category taxable amount (BT-116) × (VAT rate (BT-119) ÷ 100)
L10: For VAT Breakdown where the VAT Category is "Not subject to VAT" (O), the VAT category tax amount shall be zero.
L11: Use case
L12: UBL sample
L13: Calculation formula elements
L14: UBL example of
L15: calculations of
L16: VAT Breakdown
L17: <!-- Charge on document level -->
L18: <cac:AllowanceCharge>
L19: <cbc:ChargeIndicator>true</cbc:ChargeIndicator>
L20: <cbc:AllowanceChargeReasonCode>CG</cbc:AllowanceChargeReasonCode>
L21: <cbc:AllowanceChargeReason>Cleaning</cbc:AllowanceChargeReason>
L22: <cbc:Amount currencyID="SAR">200</cbc:Amount> (1)
L23: <cac:TaxCategory>
L24: <cbc:ID>S</cbc:ID>
L25: <cbc:Percent>15</cbc:Percent>
L26: <cac:TaxScheme>
L27: <cbc:ID>VAT</cbc:ID>
L28: </cac:TaxScheme>
L29: </cac:TaxCategory>
L30: </cac:AllowanceCharge>
L31: <!-- Allowance on document level -->
L32: <cac:AllowanceCharge>
L33: <cbc:ChargeIndicator>false</cbc:ChargeIndicator>
L34: <cbc:AllowanceChargeReasonCode>95</cbc:AllowanceChargeReasonCode>
L35: (1) Document level charge amount
L36: for category S and rate 15%
L37: (11)
L38: Document
L39: level
L40: allowance
L41: amount for category S and rate 15%
L42: (22) VAT Breakdown for category S
L43: and rate = 15%
L44: (33) Taxable amount = sum of line
L45: amount (line 1 and 3), plus document
L46: level
L47: charge
L48: amount
L49: minus
L50: document level allowance amount
L51: where category = S and rate = 15%
L52: (44) Tax Amount = Taxable amount ×
L53: (VAT rate ÷ 100)
L54: (55) VAT Breakdown for category E,
L55: and rate = 0%
L56: !
```

### Page 27

```text
L1: Version 1.2
L2: 27 / 72
L3: <cbc:AllowanceChargeReason>Discount</cbc:AllowanceChargeReason>
L4: <cbc:Amount currencyID="SAR">100</cbc:Amount> (11)
L5: <cac:TaxCategory>
L6: <cbc:ID>S</cbc:ID>
L7: <cbc:Percent>15</cbc:Percent>
L8: <cac:TaxScheme>
L9: <cbc:ID>VAT</cbc:ID>
L10: </cac:TaxScheme>
L11: </cac:TaxCategory>
L12: </cac:AllowanceCharge>
L13: <!-- VAT breakdown -->
L14: <cac:TaxTotal>
L15: <cbc:TaxAmount currencyID="SAR">885</cbc:TaxAmount>
L16: <cac:TaxSubtotal> (22)
L17: <cbc:TaxableAmount currencyID="SAR">5900</cbc:TaxableAmount> (33)
L18: <cbc:TaxAmount currencyID="SAR">885</cbc:TaxAmount> (44)
L19: <cac:TaxCategory>
L20: <cbc:ID>S</cbc:ID>
L21: <cbc:Percent>15</cbc:Percent>
L22: <cac:TaxScheme>
L23: <cbc:ID>VAT</cbc:ID>
L24: </cac:TaxScheme>
L25: </cac:TaxCategory>
L26: </cac:TaxSubtotal>
L27: <cac:TaxSubtotal> (55)
L28: <cbc:TaxableAmount currencyID="SAR">3000</cbc:TaxableAmount>
L29: <cbc:TaxAmount currencyID="SAR">0</cbc:TaxAmount>
L30: <cac:TaxCategory>
L31: <cbc:ID>E</cbc:ID>
L32: <cbc:Percent>0</cbc:Percent>
L33: <cbc:TaxExemptionReason>Reason for tax exempt</cbc:TaxExemptionReason>
L34: <cac:TaxScheme>
L35: <cbc:ID>VAT</cbc:ID>
L36: </cac:TaxScheme>
```

### Page 28

```text
L1: Version 1.2
L2: 28 / 72
L3: </cac:TaxCategory>
L4: </cac:TaxSubtotal>
L5: </cac:TaxTotal>
L6: <!-- Invoice line with VAT 15% -->
L7: <cac:InvoiceLine>
L8: <cbc:ID>1</cbc:ID>
L9: <cbc:Note>Testing note on line level</cbc:Note>
L10: <cbc:InvoicedQuantity unitCode="PCE">10</cbc:InvoicedQuantity>
L11: <cbc:LineExtensionAmount currencyID="SAR">5000.00</cbc:LineExtensionAmount>
L12: <!-- code omitted for clarity -->
L13: <cac:ClassifiedTaxCategory>
L14: <cbc:ID>S</cbc:ID>
L15: <cbc:Percent>15.00</cbc:Percent>
L16: <cac:TaxScheme>
L17: <cbc:ID>VAT</cbc:ID>
L18: </cac:TaxScheme>
L19: </cac:ClassifiedTaxCategory>
L20: <!-- Invoice line with VAT 0% -->
L21: <cac:InvoiceLine>
L22: <cbc:ID>2</cbc:ID>
L23: <cbc:InvoicedQuantity unitCode="PCE">10</cbc:InvoicedQuantity>
L24: <cbc:LineExtensionAmount currencyID="SAR">3000.00</cbc:LineExtensionAmount>
L25: <!-- code omitted for clarity -->
L26: <cac:ClassifiedTaxCategory>
L27: <cbc:ID>E</cbc:ID>
L28: <cbc:Percent>0.0</cbc:Percent>
L29: <cac:TaxScheme>
L30: <cbc:ID>VAT</cbc:ID>
L31: </cac:TaxScheme>
L32: </cac:ClassifiedTaxCategory>
L33: <!-- Invoice line with VAT 15% -->
L34: <cac:InvoiceLine>
L35: <cbc:ID>3</cbc:ID>
```

### Page 29

```text
L1: Version 1.2
L2: 29 / 72
L3: <cbc:InvoicedQuantity unitCode="PCE">10</cbc:InvoicedQuantity>
L4: <cbc:LineExtensionAmount currencyID="SAR">800.00</cbc:LineExtensionAmount>
L5: <!-- code omitted for clarity -->
L6: <cac:ClassifiedTaxCategory>
L7: <cbc:ID>S</cbc:ID>
L8: <cbc:Percent>15.00</cbc:Percent>
L9: <cac:TaxScheme>
L10: <cbc:ID>VAT</cbc:ID>
L11: </cac:TaxScheme>
L12: </cac:ClassifiedTaxCategory>
L13: 10 Rounding
L14: Rounding a numerical value means replacing it by another value that is approximately equal but has a shorter, simpler, or more explicit representation.
L15: Rounding shall be performed by using “half-up” rounding. Half-up means that half-way values are always rounded up.
L16: Use case
L17: Example
L18: For rounding to two decimals, one uses the half-up rule on the third decimal. If the third decimal is exactly 5 or
L19: higher, round up, else down.
L20: 123.4949 will be rounded to 123.49
L21: 123.4951 will be rounded to 123.50
L22: For rounding to four decimal places it is the fifth decimal that is used. If the fifth decimal is exactly 5 or higher,
L23: round up.
L24: 123.49494999 will be rounded to 123.4949
L25: 123.49495001 will be rounded to 123.4950
L26: Rules to minimize the risk of differences due to rounding as illustrated in the examples are:
L27: -
L28: All document level totals shall be rounded to two decimals for accounting;
L29: -
L30: Rounding shall be done on the final calculation results not on any intermediate results;
L31: -
L32: VAT category tax amount (BT-110) shall be rounded on document level and not as a summation of rounded Invoice line VAT amounts.
```

### Page 30

```text
L1: Version 1.2
L2: 30 / 72
L3: 11 Code lists
L4: 11.1 Introduction
L5: The following chapter contains the subsets of the restricted set of codes that are used in the mandated electronic invoice. Each of these lists is the set of codes that can be
L6: used within certain fields in the invoice and must be abided by in order to be compliant.
L7: 11.2 Code lists for coded elements
L8: The tables below give information about different codes used in the UBL syntax based on different international standards.
L9: 11.2.1 Code list for invoice type code (BT-3)
L10: The following sub-chapters give an overview of the restricted set of invoice type codes (BT-3) that is used in the Saudi Arabia electronic invoice.
L11: Invoice Type Code
L12: Document location
L13: cbc:InvoiceTypeCode
L14: Source code list
L15: Subset of UN/CEFACT code list 1001, D.16B
L16: UBL contains a list of values contained in UN/CEFACT code list 1001 to indicate the document type. The UBL document types that reflect the types defined in KSA VAT Law
L17: are Invoice, Debit note, Credit note, and Self-billed invoice. However KSA VAT Law also requires defining a Simplified Tax Invoice. To indicate Simplified Tax Invoice the
L18: standard UBL attribute “name” is defined and the first two characters of this attribute differentiate between Tax Invoice, Simplified Tax Invoice, and other types of
L19: documents.
L20: Additional flags indicating transaction type have been added as the final four positions in the “name” attribute (see Invoice transaction code in the table below).
L21: The UBL Message type is “Invoice” for all document types.
L22: There are two subtypes for all the invoices as explained below:
L23: Saudi Arabia invoice subtype (KSA-2)
L24: Description
L25: Tax Invoice
L26: The standard document/message claiming payment for goods or services supplied under conditions agreed between
L27: seller and buyer.
```

### Page 31

```text
L1: Version 1.2
L2: 31 / 72
L3: Simplified Tax Invoice
L4: The simplified document/message claiming payment for goods or services supplied under conditions agreed between
L5: seller and buyer. A simplified tax invoice contains a lower number of mandatory fields as per KSA VAT regulation
L6: Article 53 (para 8).
L7: The valid invoice type codes for Saudi Arabia electronic invoice are listed in the table below:
L8: UN/CEFACT
L9: code list 1001
L10: code (BT-3)
L11: Name
L12: Saudi Arabia invoice subtype
L13: (KSA-2)
L14: Description
L15: UBL Message
L16: type
L17: 388
L18: Tax invoice
L19: - 01 for tax invoice
L20: - 02 for simplified tax invoice
L21: Document/message claiming payment for goods or services supplied under
L22: conditions agreed between seller and buyer.
L23: Invoice
L24: 386
L25: Prepayment
L26: Invoice
L27: Document/message claiming advance payment for goods or services
L28: supplied under conditions agreed between seller and buyer.
L29: Invoice
L30: 383
L31: Debit note
L32: Document/message for providing debit information to the relevant party.
L33: Invoice
L34: 381
L35: Credit note
L36: Document/message for providing credit information to the relevant party.
L37: Credit note
L38: NOTE on UN/EDIFACT code list 1001 compliance:
L39: ● For Tax Invoice, code is 388 and subtype is 01.
L40: ex. <cbc:InvoiceTypeCode name=”0100000”>388</cbc:InvoiceTypeCode>
L41: ● For Simplified Tax Invoice, code is 388 and subtype is 02.
L42: ex. <cbc:InvoiceTypeCode name=”0200000”>388</cbc:InvoiceTypeCode>
L43: ● For tax invoice debit note, code is 383 and subtype is 01.
L44: ex. <cbc:InvoiceTypeCode name=”0100000”>383</cbc:InvoiceTypeCode>
L45: ● For simplified debit note, code is 383 and subtype is 02.
L46: ex. <cbc:InvoiceTypeCode name=”0200000”>383</cbc:InvoiceTypeCode>
L47: ● For tax invoice credit note, code is 381 and subtype is 01.
L48: ex. <cbc:InvoiceTypeCode name=”0100000”>381</cbc:InvoiceTypeCode>
L49: ● For simplified credit note, code is 381 and subtype is 02.
L50: ex. <cbc:InvoiceTypeCode name=”0200000”>381</cbc:InvoiceTypeCode>
L51: ● For Prepayment Tax Invoice, code is 386 and subtype is 01.     ex. <cbc:InvoiceTypeCode name=”0100000”>386</cbc:InvoiceTypeCode>
L52: ● For Prepayment Simplified Tax Invoice, code is 386 and subtype is 02.     ex. <cbc:InvoiceTypeCode name=”0200000”>386</cbc:InvoiceTypeCode>
L53: 11.2.2 Country code
L54: All country codes in an invoice or credit note shall be the alpha-2 code from ISO 3166-1.
L55: Document location
L56: cac:CountryCode/cbc:IdentificationCode
L57: Source code list
L58: ISO 3166 issued by General Authority for Statistics
```

### Page 32

```text
L1: Version 1.2
L2: 32 / 72
L3: 11.2.3 Currency code
L4: All currencies in an invoice or credit note shall be the alphabetic code from ISO 4217:2015
L5: Document location
L6: cbc:DocumentCurrencyCode
L7: cbc:TaxCurrencyCode
L8: cbc:*/@currencyID
L9: Source code list
L10: ISO 4217:2015
L11: 11.2.4 VAT categories code
L12: A subset of values from  UN/CEFACT code list 5305, D.16B shall be used.
L13: Document location
L14: cac:ClassifiedTaxCategory/cbc:ID
L15: cac:TaxCategory/cbc:ID
L16: Source code list
L17: Subset of UN/CEFACT code list 5305, D.16B
L18: The valid values for the electronic invoice are listed in the table below:
L19: Code
L20: from  UN/CEFACT
L21: code list 5305, D.16B
L22: Description
L23: Tax exemption (or exception)  reason code and text - specific to Saudi Arabia
L24: Code
L25: English Text
L26: Arabic Text
L27: E
L28: Exempt from
L29: Tax/التوريدات المعفاة
L30: VATEX-SA-29
L31: Financial services mentioned in Article
L32: 29 of the VAT Regulations
L33: الخدمات المالية
L34: VATEX-SA-29-7
L35: Life insurance services mentioned in
L36: Article 29 of the VAT Regulations
L37: عقد تأمين على الحياة
L38: VATEX-SA-30
L39: Real estate transactions mentioned in
L40: Article 30 of the VAT Regulations
L41: التوريدات العقارية المعفاة من
L42: الضريبة
L43: S
L44: Standard rate/ التوريدات
L45: الخاضعة للضريبة
L46: -
L47: -
L48: -
L49: Z
L50: VATEX-SA-32
L51: Export of goods
L52: صادرات السلع من المملكة
L53: VATEX-SA-33
L54: Export of services
L55: صادرات
L56: الخدمات من المملكة
```

### Page 33

```text
L1: Version 1.2
L2: 33 / 72
L3: Zero rated
L4: goods/ التوريدات الخاضعة
L5: لنسبة الصفر
L6: VATEX-SA-34-1
L7: The international transport of Goods النقل الدولي للسلع
L8: VATEX-SA-34-2
L9: international transport of passengers
L10: النقل الدولي للركاب
L11: VATEX-SA-34-3
L12: services directly connected and
L13: incidental to a Supply of international
L14: passenger transport
L15: ًالخدمات المرتبطة مباشرة أو عرضيا
L16: بتوريد النقل الدولي للركاب
L17: VATEX-SA-34-4
L18: Supply of a qualifying means of
L19: transport
L20: توريد وسائل النقل المؤهلة
L21: VATEX-SA-34-5
L22: Any services relating to Goods or
L23: passenger transportation, as defined in
L24: article twenty five of these Regulations
L25: الخدمات ذات الصلة بنقل السلع أو
L26: الركاب، وفقاً للتعريف الوارد بالمادة
L27: الخامسة والعشرين من الالئحة
L28: التنفيذية لنظام ضريبة القيامة
L29: المضافة
L30: VATEX-SA-35
L31: Medicines and medical equipment األدوية والمعدات الطبية
L32: VATEX-SA-36
L33: Qualifying metals
L34: المعادن المؤهلة
L35: VATEX-SA-EDU
L36: Private education to citizen الخدمات التعليمية الخاصة للمواطنين
L37: VATEX-SA-HEA
L38: Private healthcare to citizen الخدمات الصحية الخاصة للمواطنين
L39: VATEX-SA-MLTRY
L40: supply of qualified military goods  توريد السلع العسكرية المؤهلة
L41: O
L42: Services outside scope of
L43: tax / Not subject to
L44: VAT/التوريدات الغير
L45: خاضعة
L46: للضريبة
L47: VATEX-SA-OOS
L48: Reason is free text, to be provided by
L49: the taxpayer on case to case basis.
L50: السب ب يتم تزويده من قبل المكلف
L51: على أساس كل حالة على حدة
```

### Page 34

```text
L1: Version 1.2
L2: 34 / 72
L3: 11.2.5 Payment means type code
L4: Payment means type code shall be from UN/CEFACT code list 4461, D.16B
L5: Document location
L6: cac:PaymentMeans/cbc:PaymentMeansCode
L7: Source code list
L8: Subset of UN/CEFACT code list 4461, D.16B
L9: 11.2.6 Recommended code list for units of measure
L10: Units of measurement code are recommended to be from UN/ECE Recommendation 20, Revision 16 (2020)
L11: Document location
L12: ubl:Invoice / cac:InvoiceLine / cbc:InvoicedQuantity @
L13: unitCode
L14: Source code list
L15: Subset of UN/ECE Recommendation 20, Revision 16 (2020)
L16: 11.2.7 Recommended code list for Reason for Allowances in an Invoice
L17: Allowance reason code shall be from UNTDID 5189 code list
L18: Document location
L19: cac:AllowanceCharge / cbc:AllowanceChargeReasonCode
L20: Source code list
L21: UNTDID 5189 code list
L22: 11.2.8 Recommended code list for Reason for Charges in an Invoice
L23: Charge reason code shall be from UNTDID 7161 code list
L24: Document location
L25: cac:AllowanceCharge / cbc:AllowanceChargeReasonCode
L26: Source code list
L27: UNTDID 7161 code list
L28: 12 UBL schemas and namespaces
L29: The XML schemas used are:
L30: -
L31: UBL Invoice 2.1 (main schema) main schema) with the target namespace urn:oasis:names:specification:ubl:schema:xsd:Invoice-2
L32: -
L33: http://docs.oasis-open.org/ubl/os-UBL-2.1/xsd/common/ (common schemas)
```

### Page 35

```text
L1: Version 1.2
L2: 35 / 72
L3: 13 Transaction Validation Rules
L4: The following chapters list the subsets of different set of rules, subsets applied on the ZATCA electronic invoice.
L5: 13.1 Introduction
L6: The transaction validation rules set out in this section are the set of rules, formats, and boundaries that the XML invoice must follow. The following set of rules are
L7: included:
L8: ● Business Rules - Integrity Constraints (BR): The set of rules that governs the entire XML e-invoice at the highest level, where they dictate the general format and
L9: fields to be included in the invoice. These rules are in accordance with, and are a subset of the ISO EN16931 standards.
L10: ● Business Rules - Conditions (BR-CO): The conditions of each field and its contents
L11: ● Business Rules - VAT Standard Rate (BR-S): Rules for the invoicing fields that must hold true when line items have a standard VAT rate
L12: ● Business Rules - VAT Zero Rate (BR-Z): Rules for the invoicing fields that must hold true when line items have a zero VAT rate
L13: ● Business Rules - Exempted from VAT (BR-E): Rules for the invoicing fields that must hold true when line items are exempt from VAT
L14: ● Business Rules - Services outside scope of tax / Not subject to VAT (BR-O): Rules for the invoicing fields that must hold true when line items are  Services outside
L15: scope of tax / Not subject to VAT
L16: ● Business Rules - Code Lists (BR-S): List of general codes that are used inside field lists
L17: ● Business Rules - Decimals (BR-S): Rules governing decimals within line item details
L18: ● KSA - Business Rules (BR-KSA): Business rules
L19: ● KSA - Decimal Rules (BR-KSA-DEC): Rules that are
L20: ● KSA - Code Lists(BR-KSA-CL):
L21: ● KSA - EN16931 (BR-KSA-EN16931):
L22: ● KSA - Formats (BR-KSA-F):
L23: 13.2 Business Rules
L24: 13.2.1 Business rules - integrity constraints (BR)
L25: Rule
L26: Message
L27: Target /
L28: context
L29: Context
L30: Usage
L31: BR-02
L32: An Invoice shall have an Invoice number
L33: (BT-1).
L34: Invoice
L35: /ubl:Invoice
L36: / ubl:Invoice / cbc:ID
L37: BR-03
L38: An Invoice shall have an Invoice issue date
L39: (BT-2).
L40: Invoice
L41: ubl:Invoice
L42: / ubl:Invoice / cbc:IssueDate
```

### Page 36

```text
L1: Version 1.2
L2: 36 / 72
L3: BR-04
L4: An Invoice shall have an Invoice type code
L5: (BT-3).
L6: Invoice
L7: ubl:Invoice
L8: / ubl:Invoice / cbc:InvoiceTypeCode
L9: BR-05
L10: An Invoice shall have an Invoice currency
L11: code (BT-5).
L12: Invoice
L13: ubl:Invoice
L14: / ubl:Invoice / cbc:DocumentCurrencyCode
L15: BR-06
L16: An Invoice shall contain the Seller name
L17: (BT-27).
L18: Invoice
L19: cac:AccountingSupplierParty
L20: / ubl:Invoice / cac:AccountingSupplierParty / cac:Party /
L21: cac:PartyLegalEntity / cbc:RegistrationName
L22: BR-08
L23: An Invoice shall contain the Seller postal
L24: address (BG-5).
L25: Seller
L26: cac:AccountingSupplierParty
L27: / ubl:Invoice / cac:AccountingSupplierParty / cac:Party /
L28: cac:PostalAddress
L29: BR-09
L30: The Seller postal address (BG-5) shall
L31: contain a Seller country code (BT-40).
L32: Seller
L33: postal
L34: address
L35: cac:AccountingSupplierParty/ca
L36: c:Party/cac:PostalAddress
L37: / ubl:Invoice / cac:AccountingSupplierParty / cac:Party /
L38: cac:PostalAddress / cac:Country / cbc:IdentificationCode
L39: BR-10
L40: An Invoice shall contain the Buyer postal
L41: address (BG-8).
L42: Not applicable for simplified tax invoices
L43: and associated credit notes and debit notes
L44: (KSA-2, position 1 and 2 = 02).
L45: Customer
L46: cac:AccountingCustomerParty
L47: / ubl:Invoice / cac:AccountingCustomerParty / cac:Party /
L48: cac:PostalAddress
L49: BR-13
L50: An Invoice shall have the Invoice total
L51: amount without VAT (BT-109).
L52: Document
L53: totals
L54: cac:LegalMonetaryTotal
L55: / ubl:Invoice / cac:LegalMonetaryTotal /
L56: cbc:TaxExclusiveAmount
L57: BR-14
L58: An Invoice shall have the Invoice total
L59: amount with VAT (BT-112).
L60: Document
L61: totals
L62: cac:LegalMonetaryTotal
L63: / ubl:Invoice / cac:LegalMonetaryTotal /
L64: cbc:TaxInclusiveAmount
L65: BR-15
L66: An Invoice shall have the Amount due for
L67: payment (BT-115).
L68: Document
L69: totals
L70: cac:LegalMonetaryTotal
L71: / ubl:Invoice / cac:LegalMonetaryTotal / cbc:PayableAmount
L72: BR-16
L73: An Invoice shall have at least one Invoice
L74: line (BG-25)
L75: Invoice
L76: /ubl:Invoice
L77: / ubl:Invoice / cac:InvoiceLine
L78: BR-21
L79: Each Invoice line (BG-25) shall have an
L80: Invoice line identifier (BT-126).
L81: Invoice line
L82: cac:InvoiceLine
L83: / ubl:Invoice / cac:InvoiceLine / cbc:ID
L84: BR-22
L85: Each Invoice line (BG-25) shall have an
L86: Invoiced quantity (BT-129).
L87: Invoice line
L88: cac:InvoiceLine
L89: / ubl:Invoice / cac:InvoiceLine / cbc:InvoicedQuantity
L90: BR-24
L91: Each Invoice line (BG-25) shall have an
L92: Invoice line net amount (BT-131).
L93: Invoice line
L94: cac:InvoiceLine
L95: / ubl:Invoice / cac:InvoiceLine / cbc:LineExtensionAmount
L96: BR-25
L97: Each Invoice line (BG-25) shall contain the
L98: Item name (BT-153).
L99: Item
L100: informatio
L101: n
L102: cac:InvoiceLine
L103: / ubl:Invoice / cac:InvoiceLine / cac:Item / cbc:Name
```

### Page 37

```text
L1: Version 1.2
L2: 37 / 72
L3: BR-26
L4: Each Invoice line (BG-25) shall contain the
L5: Item net price (BT-146).
L6: Price
L7: details
L8: cac:InvoiceLine
L9: / ubl:Invoice / cac:InvoiceLine / cac:Price / cbc:PriceAmount
L10: BR-31
L11: Each Document level allowance (BG-20)
L12: shall have a Document level allowance
L13: amount (BT-92).
L14: Document
L15: level
L16: allowances
L17: /ubl:Invoice/cac:AllowanceChar
L18: ge[cbc:ChargeIndicator =
L19: false()]
L20: / ubl:Invoice / cac:AllowanceCharge / cbc:Amount
L21: BR-32
L22: Each Document level allowance (BG-20)
L23: shall have a Document level allowance VAT
L24: category code (BT-95).
L25: Document
L26: level
L27: allowances
L28: /ubl:Invoice/cac:AllowanceChar
L29: ge[cbc:ChargeIndicator =
L30: false()]
L31: / ubl:Invoice / cac:AllowanceCharge / cac:TaxCategory / cbc:ID
L32: BR-36
L33: Each Document level charge (BG-21) shall
L34: have a Document level charge amount (BT-
L35: 99).
L36: Document
L37: level
L38: charges
L39: /ubl:Invoice/cac:AllowanceChar
L40: ge[cbc:ChargeIndicator = true()]
L41: / ubl:Invoice / cac:AllowanceCharge / cbc:Amount
L42: BR-37
L43: Each Document level charge (BG-21) shall
L44: have a Document level charge VAT
L45: category code (BT-102).
L46: Document
L47: level
L48: charges
L49: /ubl:Invoice/cac:AllowanceChar
L50: ge[cbc:ChargeIndicator = true()]
L51: / ubl:Invoice / cac:AllowanceCharge / cac:TaxCategory / cbc:ID
L52: BR-41
L53: Each Invoice line allowance (BG-27) shall
L54: have an Invoice line allowance amount (BT-
L55: 136).
L56: Invoice line
L57: allowances
L58: //cac:InvoiceLine/cac:Allowanc
L59: eCharge[cbc:ChargeIndicator =
L60: false()]
L61: / ubl:Invoice / cac:InvoiceLine / cac:AllowanceCharge /
L62: cbc:Amount
L63: BR-43
L64: Each Invoice line charge (BG-28) shall have
L65: an Invoice line charge amount (BT-141).
L66: Invoice line
L67: charges
L68: //cac:InvoiceLine/cac:Allowanc
L69: eCharge[cbc:ChargeIndicator =
L70: true()]
L71: / ubl:Invoice / cac:InvoiceLine / cac:AllowanceCharge /
L72: cbc:Amount
L73: BR-45
L74: Each VAT breakdown (BG-23) shall have a
L75: VAT category taxable amount (BT-116).
L76: VAT
L77: breakdown
L78: cac:TaxTotal/cac:TaxSubtotal
L79: / ubl:Invoice / cac:TaxTotal / cac:TaxSubtotal /
L80: cbc:TaxableAmount
L81: BR-46
L82: Each VAT breakdown (BG-23) shall have a
L83: VAT category tax amount (BT-117).
L84: VAT
L85: breakdown
L86: cac:TaxTotal/cac:TaxSubtotal
L87: / ubl:Invoice / cac:TaxTotal / cac:TaxSubtotal / cbc:TaxAmount
L88: BR-47
L89: Each VAT breakdown (BG-23) shall be
L90: defined through a VAT category code (BT-
L91: 118).
L92: VAT
L93: breakdown
L94: cac:TaxTotal/cac:TaxSubtotal
L95: / ubl:Invoice / cac:TaxTotal / cac:TaxSubtotal /
L96: cac:TaxCategory / cbc:ID
L97: BR-48
L98: Each VAT breakdown (BG-23) shall have a
L99: VAT category rate (BT-119), except if the
L100: Invoice is not subject to VAT.
L101: VAT
L102: breakdown
L103: cac:TaxTotal/cac:TaxSubtotal
L104: / ubl:Invoice / cac:TaxTotal / cac:TaxSubtotal /
L105: cac:TaxCategory / cbc:Percent
L106: BR-49
L107: A Payment instruction (BG-16) shall specify
L108: the Payment means type code (BT-81).
L109: Payment
L110: instructions
L111: cac:PaymentMeans
L112: / ubl:Invoice / cac:PaymentMeans / cbc:PaymentMeansCode
L113: BR-53
L114: If the VAT accounting currency code (BT-6)
L115: is present, then the Invoice total VAT
L116: Document
L117: totals
L118: /ubl:Invoice
L119: / ubl:Invoice / cac:TaxTotal / cbc:TaxAmount
```

### Page 38

```text
L1: Version 1.2
L2: 38 / 72
L3: amount in accounting currency (BT-111)
L4: shall be provided.
L5: BR-55
L6: Each Preceding Invoice reference (BG-3)
L7: shall contain a Preceding Invoice reference
L8: (BT-25).
L9: Preceding
L10: invoice
L11: reference
L12: cac:BillingReference
L13: / ubl:Invoice / cac:BillingReference /
L14: cac:InvoiceDocumentReference / cbc:ID
L15: 13.2.2 Business rules – conditions (BR-CO)
L16: Rule
L17: Message
L18: Target /
L19: context
L20: Context
L21: Usage
L22: BR-CO-04
L23: Each Invoice line (BG-25) shall be
L24: categorized with an Invoiced item VAT
L25: category code (BT-151).
L26: Invoice line
L27: cac:InvoiceLine
L28: / ubl:Invoice / cac:InvoiceLine / cac:Item /
L29: cac:ClassifiedTaxCategory / cbc:ID
L30: BR-CO-10
L31: Sum of Invoice line net amount (BT-106)
L32: = Σ Invoice line net amount (BT-131).
L33: Document
L34: totals
L35: cac:LegalMonetaryTotal
L36: / ubl:Invoice / cac:LegalMonetaryTotal /
L37: cbc:LineExtensionAmount
L38: BR-CO-11
L39: Sum of allowances on document level
L40: (BT-107) = Σ Document level allowance
L41: amount (BT-92).
L42: Document
L43: totals
L44: cac:LegalMonetaryTotal
L45: / ubl:Invoice / cac:LegalMonetaryTotal /
L46: cbc:AllowanceTotalAmount
L47: BR-CO-12
L48: Sum of charges on document level (BT-
L49: 108) = Σ Document level charge amount
L50: (BT-99).
L51: Document
L52: totals
L53: cac:LegalMonetaryTotal
L54: / ubl:Invoice / cac:LegalMonetaryTotal /
L55: cbc:ChargeTotalAmount
L56: BR-CO-13
L57: Invoice total amount without VAT (BT-
L58: 109) = Σ Invoice line net amount (BT-131)
L59: - Sum of allowances on document level
L60: (BT-107) + Sum of charges on document
L61: level (BT-108).
L62: Document
L63: totals
L64: cac:LegalMonetaryTotal
L65: / ubl:Invoice / cac:LegalMonetaryTotal /
L66: cbc:TaxExclusiveAmount
L67: BR-CO-14
L68: Invoice total VAT amount (BT-110) = Σ
L69: VAT category tax amount (BT-117).
L70: Document
L71: totals
L72: /ubl:Invoice/cac:TaxTotal
L73: / ubl:Invoice / cac:TaxTotal / cbc:TaxAmount
L74: BR-CO-15
L75: Invoice total amount with VAT (BT-112) =
L76: Invoice total amount without VAT (BT-
L77: 109) + Invoice total VAT amount (BT-110).
L78: Document
L79: totals
L80: cac:LegalMonetaryTotal
L81: / ubl:Invoice / cac:LegalMonetaryTotal /
L82: cbc:TaxInclusiveAmount
L83: BR-CO-16
L84: Amount due for payment (BT-115) =
L85: Invoice total amount with VAT (BT-112) -
L86: Document
L87: totals
L88: cac:LegalMonetaryTotal
L89: / ubl:Invoice / cac:LegalMonetaryTotal / cbc:PayableAmount
```

### Page 39

```text
L1: Version 1.2
L2: 39 / 72
L3: Pre-Paid amount (BT-113) + Rounding
L4: amount (BT-114)
L5: BR-CO-17
L6: VAT category tax amount (BT-117) = VAT
L7: category taxable amount (BT-116) x (VAT
L8: category rate (BT-119) / 100), rounded to
L9: two decimals.
L10: VAT
L11: breakdown
L12: /ubl:Invoice/cac:TaxTotal/ca
L13: c:TaxSubtotal
L14: / ubl:Invoice / cac:TaxTotal / cac:TaxSubtotal / cbc:TaxAmount
L15: BR-CO-18
L16: An Invoice shall at least have one VAT
L17: breakdown group (BG-23).
L18: VAT
L19: breakdown
L20: /ubl:Invoice
L21: / ubl:Invoice / cac:TaxTotal / cac:TaxSubtotal
L22: 13.2.3 Business rules - VAT standard and reduced rate (BR-S)
L23: Rule
L24: Message
L25: Context
L26: Usage
L27: BR-S-06
L28: In a Document level allowance (BG-20) where
L29: the Document level allowance VAT category
L30: code (BT-95) is "Standard rated" the Document
L31: level allowance VAT rate (BT-96) shall be
L32: greater than zero.
L33: cac:AllowanceCharge[cbc:ChargeIndic
L34: ator=false()]/cac:TaxCategory[normali
L35: ze-
L36: space(cbc:ID)='S'][cac:TaxScheme/nor
L37: malize-space(upper-
L38: case(cbc:ID))='VAT']
L39: / ubl:Invoice / cac:AllowanceCharge / cac:TaxCategory /
L40: cbc:Percent
L41: BR-S-07
L42: In a Document level charge (BG-21) where the
L43: Document level charge VAT category code (BT-
L44: 102) is "Standard rated" the Document level
L45: charge VAT rate (BT-103) shall be greater than
L46: zero.
L47: cac:AllowanceCharge[cbc:ChargeIndic
L48: ator=true()]/cac:TaxCategory[normaliz
L49: e-
L50: space(cbc:ID)='S'][cac:TaxScheme/nor
L51: malize-space(upper-
L52: case(cbc:ID))='VAT']
L53: / ubl:Invoice / cac:AllowanceCharge / cac:TaxCategory /
L54: cbc:Percent
L55: BR-S-08
L56: In a VAT breakdown (BG-23) where the VAT
L57: category code (BT-118) is " Standard rated" the
L58: VAT category taxable amount (BT-116) shall
L59: equal the sum of Invoice line net amounts (BT-
L60: 131) minus the sum of Document level
L61: allowance amounts (BT-92) plus the sum of
L62: Document level charge amounts (BT-99) where
L63: the VAT category codes (BT-151, BT-95, BT-
L64: 102) are "Standard Rate".
L65: cac:TaxTotal/cac:TaxSubtotal/cac:TaxC
L66: ategory[normalize-space(cbc:ID) =
L67: 'S'][cac:TaxScheme/normalize-
L68: space(upper-case(cbc:ID))='VAT']
L69: / ubl:Invoice / cac:TaxTotal / cac:TaxSubtotal /
L70: cbc:TaxableAmount
L71: BR-S-09
L72: The VAT category tax amount (BT-117) in a
L73: VAT breakdown (BG-23) where VAT category
L74: cac:TaxTotal/cac:TaxSubtotal/cac:TaxC
L75: ategory[normalize-space(cbc:ID) =
L76: / ubl:Invoice / cac:TaxTotal / cac:TaxSubtotal /
L77: cbc:TaxAmount
```

### Page 40

```text
L1: Version 1.2
L2: 40 / 72
L3: code (BT-118) is "Standard rated" shall equal
L4: the VAT category taxable amount (BT-116)
L5: multiplied by the VAT category rate (BT-119) /
L6: 100), rounded to two decimals.
L7: 'S'][cac:TaxScheme/normalize-
L8: space(upper-case(cbc:ID))='VAT']
L9: BR-S-10
L10: A VAT breakdown (BG-23) with VAT Category
L11: code (BT-118) "Standard rate" shall not have a
L12: VAT exemption reason code (BT-121) or VAT
L13: exemption reason text (BT-120).
L14: cac:TaxTotal/cac:TaxSubtotal/cac:TaxC
L15: ategory[normalize-space(cbc:ID) =
L16: 'S'][cac:TaxScheme/normalize-
L17: space(upper-case(cbc:ID))='VAT']
L18: / ubl:Invoice / cac:TaxTotal / cac:TaxSubtotal /
L19: cac:TaxCategory / cbc:TaxExemptionReasonCode
L20: / ubl:Invoice / cac:TaxTotal / cac:TaxSubtotal /
L21: cac:TaxCategory / cbc:TaxExemptionReason
L22: 13.2.4 Business rules - VAT zero rate (BR-Z)
L23: Rule
L24: Message
L25: Context
L26: Usage
L27: BR-Z-01
L28: An Invoice that contains an Invoice line (BG-25),
L29: a Document level allowance (BG-20) or a
L30: Document level charge (BG-21) where the VAT
L31: category code (BT-151 or BT-95 or BT-102) is
L32: "Zero rated" shall contain in the VAT
L33: breakdown (BG-23) at least exactly one VAT
L34: category code (BT-118) equal with "Zero rated".
L35: /ubl:Invoice/cac:TaxTotal/cac:TaxSu
L36: btotal
L37: / ubl:Invoice / cac:TaxTotal / cac:TaxSubtotal /
L38: cac:TaxCategory / cbc:ID
L39: BR-Z-05
L40: In an Invoice line (BG-25) where the Invoiced
L41: item VAT category code (BT-151) is "Zero rated"
L42: the Invoiced item VAT rate (BT-152) shall be 0
L43: (zero).
L44: cac:InvoiceLine/cac:Item/cac:Classifi
L45: edTaxCategory[normalize-
L46: space(cbc:ID) =
L47: 'Z'][cac:TaxScheme/normalize-
L48: space(upper-case(cbc:ID))='VAT']
L49: / ubl:Invoice / cac:InvoiceLine / cac:Item /
L50: cac:ClassifiedTaxCategory / cbc:Percent
L51: BR-Z-06
L52: In a Document level allowance (BG-20) where
L53: the Document level allowance VAT category
L54: code (BT-95) is "Zero rated" the Document level
L55: allowance VAT rate (BT-96) shall be 0 (zero).
L56: cac:AllowanceCharge[cbc:ChargeIndi
L57: cator=false()]/cac:TaxCategory[norm
L58: alize-
L59: space(cbc:ID)='Z'][cac:TaxScheme/no
L60: rmalize-space(upper-
L61: case(cbc:ID))='VAT']
L62: / ubl:Invoice / cac:AllowanceCharge / cac:TaxCategory /
L63: cbc:Percent
```

### Page 41

```text
L1: Version 1.2
L2: 41 / 72
L3: BR-Z-07
L4: In a Document level charge (BG-21) where the
L5: Document level charge VAT category code (BT-
L6: 102) is "Zero rated" the Document level charge
L7: VAT rate (BT-103) shall be 0 (zero).
L8: cac:AllowanceCharge[cbc:ChargeIndi
L9: cator=true()]/cac:TaxCategory[norm
L10: alize-
L11: space(cbc:ID)='Z'][cac:TaxScheme/no
L12: rmalize-space(upper-
L13: case(cbc:ID))='VAT']
L14: / ubl:Invoice / cac:AllowanceCharge / cac:TaxCategory /
L15: cbc:Percent
L16: BR-Z-08
L17: In a VAT breakdown (BG-23) where the VAT
L18: category code (BT-118) is " Zero rated" the VAT
L19: category taxable amount (BT-116) shall equal
L20: the sum of Invoice line net amounts (BT-131)
L21: minus the sum of Document level allowance
L22: amounts (BT-92) plus the sum of Document
L23: level charge amounts (BT-99) where the VAT
L24: category codes (BT-151, BT-95, BT-102) are
L25: "Zero Rated".
L26: cac:TaxTotal/cac:TaxSubtotal/cac:Ta
L27: xCategory[normalize-space(cbc:ID) =
L28: 'Z'][cac:TaxScheme/normalize-
L29: space(upper-case(cbc:ID))='VAT']
L30: / ubl:Invoice / cac:TaxTotal / cac:TaxSubtotal /
L31: cbc:TaxableAmount
L32: BR-Z-09
L33: The VAT category tax amount (BT-117) in a VAT
L34: breakdown (BG-23) where VAT category code
L35: (BT-118) is "Zero rated" shall equal 0 (zero).
L36: cac:TaxTotal/cac:TaxSubtotal/cac:Ta
L37: xCategory[normalize-space(cbc:ID) =
L38: 'Z'][cac:TaxScheme/normalize-
L39: space(upper-case(cbc:ID))='VAT']
L40: / ubl:Invoice / cac:TaxTotal / cac:TaxSubtotal / cbc:TaxAmount
L41: 13.2.5 Business rules - Exempted from VAT (BR-E)
L42: Rule
L43: Message
L44: Context
L45: Usage
L46: BR-E-01
L47: An Invoice that contains an Invoice line (BG-25), a
L48: Document level allowance (BG-20) or a
L49: Document level charge (BG-21) where the VAT
L50: category code (BT-151 or BT-95 or BT-102) is
L51: "Exempt from VAT" shall contain at least exactly
L52: one VAT breakdown (BG-23) with the VAT
L53: category code (BT-118) equal to "Exempt from
L54: VAT".
L55: /ubl:Invoice/cac:TaxTotal/cac:TaxS
L56: ubtotal
L57: / ubl:Invoice / cac:TaxTotal / cac:TaxSubtotal /
L58: cac:TaxCategory / cbc:ID
L59: BR-E-05
L60: In an Invoice line (BG-25) where the Invoiced
L61: item VAT category code (BT-151) is "Exempt from
L62: cac:InvoiceLine/cac:Item/cac:Classi
L63: fiedTaxCategory[normalize-
L64: / ubl:Invoice / cac:InvoiceLine / cac:Item /
L65: cac:ClassifiedTaxCategory / cbc:Percent
```

### Page 42

```text
L1: Version 1.2
L2: 42 / 72
L3: VAT", the Invoiced item VAT rate (BT-152) shall
L4: be 0 (zero).
L5: space(cbc:ID) =
L6: 'E'][cac:TaxScheme/normalize-
L7: space(upper-case(cbc:ID))='VAT']
L8: BR-E-06
L9: In a Document level allowance (BG-20) where the
L10: Document level allowance VAT category code
L11: (BT-95) is "Exempt from VAT", the Document
L12: level allowance VAT rate (BT-96) shall be 0 (zero).
L13: cac:AllowanceCharge[cbc:ChargeIn
L14: dicator=false()]/cac:TaxCategory[n
L15: ormalize-
L16: space(cbc:ID)='E'][cac:TaxScheme/
L17: normalize-space(upper-
L18: case(cbc:ID))='VAT']
L19: / ubl:Invoice / cac:AllowanceCharge / cac:TaxCategory /
L20: cbc:Percent
L21: BR-E-07
L22: In a Document level charge (BG-21) where the
L23: Document level charge VAT category code (BT-
L24: 102) is "Exempt from VAT", the Document level
L25: charge VAT rate (BT-103) shall be 0 (zero).
L26: cac:AllowanceCharge[cbc:ChargeIn
L27: dicator=true()]/cac:TaxCategory[no
L28: rmalize-
L29: space(cbc:ID)='E'][cac:TaxScheme/
L30: normalize-space(upper-
L31: case(cbc:ID))='VAT']
L32: / ubl:Invoice / cac:AllowanceCharge / cac:TaxCategory /
L33: cbc:Percent
L34: BR-E-08
L35: In a VAT breakdown (BG-23) where the VAT
L36: category code (BT-118) is " Exempt from VAT" the
L37: VAT category taxable amount (BT-116) shall equal
L38: the sum of Invoice line net amounts (BT-131)
L39: minus the sum of Document level allowance
L40: amounts (BT-92) plus the sum of Document level
L41: charge amounts (BT-99) where the VAT category
L42: codes (BT-151, BT-95, BT-102) are "Exempt from
L43: VAT".
L44: cac:TaxTotal/cac:TaxSubtotal/cac:T
L45: axCategory[normalize-
L46: space(cbc:ID) =
L47: 'E'][cac:TaxScheme/normalize-
L48: space(upper-case(cbc:ID))='VAT']
L49: / ubl:Invoice / cac:TaxTotal / cac:TaxSubtotal /
L50: cbc:TaxableAmount
L51: BR-E-09
L52: The VAT category tax amount (BT-117) In a VAT
L53: breakdown (BG-23) where the VAT category code
L54: (BT-118) equals "Exempt from VAT" shall equal 0
L55: (zero).
L56: cac:TaxTotal/cac:TaxSubtotal/cac:T
L57: axCategory[normalize-
L58: space(cbc:ID) =
L59: 'E'][cac:TaxScheme/normalize-
L60: space(upper-case(cbc:ID))='VAT']
L61: / ubl:Invoice / cac:TaxTotal / cac:TaxSubtotal / cbc:TaxAmount
```

### Page 43

```text
L1: Version 1.2
L2: 43 / 72
L3: 13.2.6 Business rules - Not subject to VAT (BR-O)
L4: Rule
L5: Message
L6: Context
L7: Usage
L8: BR-O-01
L9: An Invoice that contains an Invoice line (BG-25), a
L10: Document level allowance (BG-20) or a
L11: Document level charge (BG-21) where the VAT
L12: category code (BT-151 or BT-95 or BT-102) is "Not
L13: subject to VAT" shall contain at least exactly one
L14: VAT breakdown group (BG-23) with the VAT
L15: category code (BT-118) equal to "Not subject to
L16: VAT".
L17: /ubl:Invoice/cac:TaxTotal/cac:TaxS
L18: ubtotal
L19: / ubl:Invoice / cac:TaxTotal / cac:TaxSubtotal /
L20: cac:TaxCategory / cbc:ID
L21: BR-O-08
L22: In a VAT breakdown (BG-23) where the VAT
L23: category code (BT-118) is " Not subject to VAT"
L24: the VAT category taxable amount (BT-116) shall
L25: equal the sum of Invoice line net amounts (BT-
L26: 131) minus the sum of Document level allowance
L27: amounts (BT-92) plus the sum of Document level
L28: charge amounts (BT-99) where the VAT category
L29: codes (BT-151, BT-95, BT-102) are "Not subject to
L30: VAT".
L31: cac:TaxTotal/cac:TaxSubtotal/cac:T
L32: axCategory[normalize-
L33: space(cbc:ID) =
L34: 'O'][cac:TaxScheme/normalize-
L35: space(upper-case(cbc:ID))='VAT']
L36: / ubl:Invoice / cac:TaxTotal / cac:TaxSubtotal /
L37: cbc:TaxableAmount
L38: BR-O-09
L39: The VAT category tax amount (BT-117) in a VAT
L40: breakdown (BG-23) where the VAT category code
L41: (BT-118) is "Not subject to VAT" shall be 0 (zero).
L42: cac:TaxTotal/cac:TaxSubtotal/cac:T
L43: axCategory[normalize-
L44: space(cbc:ID) =
L45: 'O'][cac:TaxScheme/normalize-
L46: space(upper-case(cbc:ID))='VAT']
L47: / ubl:Invoice / cac:TaxTotal / cac:TaxSubtotal /
L48: cbc:TaxAmountTaxAmount
L49: BR-O-13
L50: An Invoice that contains a VAT breakdown group
L51: (BG-23) with a VAT category code (BT-118) "Not
L52: subject to VAT" shall not contain Document level
L53: allowances (BG-20) where Document level
L54: allowance VAT category code (BT-95) is not "Not
L55: subject to VAT".
L56: /ubl:Invoice
L57: / ubl:Invoice / cac:AllowanceCharge / cac:TaxCategory / cbc:ID
L58: 13.2.7 Business rules – Code lists (BR-CL)
L59: Rule
L60: Message
L61: Context
L62: Usage
```

### Page 44

```text
L1: Version 1.2
L2: 44 / 72
L3: BR-CL-01
L4: The document type code MUST be coded by the
L5: invoice and credit note related code lists of
L6: UNTDID 1001.
L7: cbc:InvoiceTypeCode |
L8: cbc:CreditNoteTypeCode
L9: / ubl:Invoice / cbc:InvoiceTypeCode
L10: BR-CL-03
L11: currencyID MUST be coded using ISO code list
L12: 4217 alpha-3
L13: cbc:Amount | cbc:BaseAmount |
L14: cbc:PriceAmount | cbc:TaxAmount
L15: | cbc:TaxableAmount |
L16: cbc:LineExtensionAmount |
L17: cbc:TaxExclusiveAmount |
L18: cbc:TaxInclusiveAmount |
L19: cbc:AllowanceTotalAmount |
L20: cbc:ChargeTotalAmount |
L21: cbc:PrepaidAmount |
L22: cbc:PayableRoundingAmount |
L23: cbc:PayableAmount
L24: / ubl:Invoice / cac:AllowanceCharge / cbc:Amount
L25: / ubl:Invoice / cac:AllowanceCharge / cbc:BaseAmount
L26: / ubl:Invoice / cac:TaxTotal / cbc:TaxAmount
L27: / ubl:Invoice / cac:TaxTotal / cac:TaxSubtotal /
L28: cbc:TaxableAmount
L29: / ubl:Invoice / cac:LegalMonetaryTotal /
L30: cbc:LineExtensionAmount
L31: / ubl:Invoice / cac:LegalMonetaryTotal /
L32: cbc:TaxExclusiveAmount
L33: / ubl:Invoice / cac:LegalMonetaryTotal /
L34: cbc:TaxInclusiveAmount
L35: / ubl:Invoice / cac:LegalMonetaryTotal /
L36: cbc:AllowanceTotalAmount
L37: / ubl:Invoice / cac:LegalMonetaryTotal /
L38: cbc:ChargeTotalAmount
L39: / ubl:Invoice / cac:LegalMonetaryTotal / cbc:PrepaidAmount
L40: / ubl:Invoice / cac:LegalMonetaryTotal /
L41: cbc:PayableRoundingAmount
L42: / ubl:Invoice / cac:LegalMonetaryTotal / cbc:PayableAmount
L43: / ubl:Invoice / cac:InvoiceLine / cbc:LineExtensionAmount
L44: / ubl:Invoice / cac:InvoiceLine / cac:AllowanceCharge /
L45: cbc:Amount
L46: / ubl:Invoice / cac:InvoiceLine / cac:AllowanceCharge /
L47: cbc:BaseAmount
L48: / ubl:Invoice / cac:InvoiceLine / cac:Price / cbc:PriceAmount
L49: / ubl:Invoice / cac:InvoiceLine / cac:Price /
L50: cac:AllowanceCharge / cbc:Amount / @currencyID
L51: / ubl:Invoice / cac:InvoiceLine / cac:Price /
L52: cac:AllowanceCharge / cbc:BaseAmount
L53: / ubl:Invoice / cac:InvoiceLine/cac:TaxTotal/
L54: cac:TaxSubtotal/cbc:TaxableAmount
L55: / ubl:Invoice / cac:InvoiceLine/cac:TaxTotal/cac:TaxSubtotal/
L56: cbc:TaxAmount
```

### Page 45

```text
L1: Version 1.2
L2: 45 / 72
L3: BR-CL-04
L4: Invoice currency code MUST be coded using ISO
L5: code list 4217 alpha-3
L6: cbc:DocumentCurrencyCode
L7: / ubl:Invoice / cbc:DocumentCurrencyCode
L8: BR-CL-05
L9: Tax currency code MUST be coded using ISO
L10: code list 4217 alpha-3
L11: cbc:TaxCurrencyCode
L12: / ubl:Invoice / cbc:TaxCurrencyCode
L13: BR-CL-14
L14: Country codes in an invoice MUST be coded
L15: using ISO code list 3166-1
L16: cac:Country/cbc:IdentificationCode
L17: / ubl:Invoice / cac:AccountingSupplierParty / cac:Party /
L18: cac:PostalAddress / cac:Country / cbc:IdentificationCode
L19: / ubl:Invoice / cac:AccountingCustomerParty / cac:Party /
L20: cac:PostalAddress / cac:Country / cbc:IdentificationCode
L21: / ubl:Invoice / cac:Delivery / cac:DeliveryLocation /
L22: cac:Address / cac:Country / cbc:IdentificationCode
L23: BR-CL-16
L24: Payment means in an invoice MUST be coded
L25: using UNCL4461 code list
L26: cac:PaymentMeans/cbc:PaymentM
L27: eansCode
L28: / ubl:Invoice / cac:PaymentMeans / cbc:PaymentMeansCode
L29: BR-CL-18
L30: Invoice tax categories MUST be coded using
L31: UNCL5305 code list
L32: cac:TaxCategory/cbc:ID
L33: / ubl:Invoice / cac:AllowanceCharge / cac:TaxCategory / cbc:ID
L34: / ubl:Invoice / cac:TaxTotal / cac:TaxSubtotal /
L35: cac:TaxCategory / cbc:ID
L36: / ubl:Invoice / cac:InvoiceLine / cac:Item /
L37: cac:ClassifiedTaxCategory / cbc:ID
L38: / ubl:Invoice /cac:InvoiceLine/cac:TaxTotal/cac:TaxSubtotal/
L39: cac:TaxCategory/ cbc:ID
L40: 13.2.8 Business rules – Decimals (BR-DEC)
L41: Rule
L42: Message
L43: Context
L44: Usage
L45: BR-DEC-01
L46: The allowed maximum number of decimals for
L47: the Document level allowance amount (BT-92)
L48: is 2.
L49: /ubl:Invoice/cac:AllowanceCharge[c
L50: bc:ChargeIndicator = false()]
L51: / ubl:Invoice / cac:AllowanceCharge / cbc:Amount
L52: BR-DEC-02
L53: The allowed maximum number of decimals for
L54: the Document level allowance base amount
L55: (BT-93) is 2.
L56: /ubl:Invoice/cac:AllowanceCharge[c
L57: bc:ChargeIndicator = false()]
L58: / ubl:Invoice / cac:AllowanceCharge / cbc:BaseAmount
```

### Page 46

```text
L1: Version 1.2
L2: 46 / 72
L3: BR-DEC-05
L4: The allowed maximum number of decimals for
L5: the Document level charge amount (BT-99) is 2.
L6: /ubl:Invoice/cac:AllowanceCharge[c
L7: bc:ChargeIndicator = true()]
L8: / ubl:Invoice / cac:AllowanceCharge / cbc:Amount
L9: BR-DEC-06
L10: The allowed maximum number of decimals for
L11: the Document level charge base amount (BT-
L12: 100) is 2.
L13: /ubl:Invoice/cac:AllowanceCharge[c
L14: bc:ChargeIndicator = true()]
L15: / ubl:Invoice / cac:AllowanceCharge / cbc:BaseAmount
L16: BR-DEC-09
L17: The allowed maximum number of decimals for
L18: the Sum of Invoice line net amount (BT-106) is
L19: 2.
L20: cac:LegalMonetaryTotal
L21: / ubl:Invoice / cac:LegalMonetaryTotal /
L22: cbc:LineExtensionAmount
L23: BR-DEC-10
L24: The allowed maximum number of decimals for
L25: the Sum of allowances on document level (BT-
L26: 107) is 2.
L27: cac:LegalMonetaryTotal
L28: / ubl:Invoice / cac:LegalMonetaryTotal /
L29: cbc:AllowanceTotalAmount
L30: BR-DEC-11
L31: The allowed maximum number of decimals for
L32: the Sum of charges on document level (BT-108)
L33: is 2.
L34: cac:LegalMonetaryTotal
L35: / ubl:Invoice / cac:LegalMonetaryTotal /
L36: cbc:ChargeTotalAmount
L37: BR-DEC-12
L38: The allowed maximum number of decimals for
L39: the Invoice total amount without VAT (BT-109)
L40: is 2.
L41: cac:LegalMonetaryTotal
L42: / ubl:Invoice / cac:LegalMonetaryTotal /
L43: cbc:TaxExclusiveAmount
L44: BR-DEC-13
L45: The allowed maximum number of decimals for
L46: the Invoice total VAT amount (BT-110) is 2.
L47: cac:TaxTotal
L48: / ubl:Invoice / cac:TaxTotal / cbc:TaxAmount
L49: BR-DEC-14
L50: The allowed maximum number of decimals for
L51: the Invoice total amount with VAT (BT-112) is 2.
L52: cac:LegalMonetaryTotal
L53: / ubl:Invoice / cac:LegalMonetaryTotal /
L54: cbc:TaxInclusiveAmount
L55: BR-DEC-15
L56: The allowed maximum number of decimals for
L57: the Invoice total VAT amount in accounting
L58: currency (BT-111) is 2.
L59: cac:TaxTotal
L60: / ubl:Invoice / cac:TaxTotal / cbc:TaxAmount
L61: BR-DEC-16
L62: The allowed maximum number of decimals for
L63: the Pre-Paid amount (BT-113) is 2.
L64: cac:LegalMonetaryTotal
L65: / ubl:Invoice / cac:LegalMonetaryTotal / cbc:PrepaidAmount
L66: BR-DEC-17
L67: The allowed maximum number of decimals for
L68: the Rounding amount (BT-114) is 2.
L69: cac:LegalMonetaryTotal
L70: / ubl:Invoice / cac:LegalMonetaryTotal /
L71: cbc:PayableRoundingAmount
L72: BR-DEC-18
L73: The allowed maximum number of decimals for
L74: the Amount due for payment (BT-115) is 2.
L75: cac:LegalMonetaryTotal
L76: / ubl:Invoice / cac:LegalMonetaryTotal / cbc:PayableAmount
L77: BR-DEC-19
L78: The allowed maximum number of decimals for
L79: the VAT category taxable amount (BT-116) is 2.
L80: cac:TaxTotal/cac:TaxSubtotal
L81: / ubl:Invoice / cac:TaxTotal / cac:TaxSubtotal /
L82: cbc:TaxableAmount
```

### Page 47

```text
L1: Version 1.2
L2: 47 / 72
L3: BR-DEC-20
L4: The allowed maximum number of decimals for
L5: the VAT category tax amount (BT-117) is 2.
L6: cac:TaxTotal/cac:TaxSubtotal
L7: / ubl:Invoice / cac:TaxTotal / cac:TaxSubtotal /
L8: cbc:TaxAmount
L9: BR-DEC-23
L10: The allowed maximum number of decimals for
L11: the Invoice line net amount (BT-131) is 2.
L12: cac:InvoiceLine
L13: / ubl:Invoice / cac:InvoiceLine / cbc:LineExtensionAmount
L14: BR-DEC-24
L15: The allowed maximum number of decimals for
L16: the Invoice line allowance amount (BT-136) is 2.
L17: //cac:InvoiceLine/cac:AllowanceChar
L18: ge[cbc:ChargeIndicator = false()]
L19: / ubl:Invoice / cac:InvoiceLine / cac:AllowanceCharge /
L20: cbc:Amount
L21: BR-DEC-25
L22: The allowed maximum number of decimals for
L23: the Invoice line allowance base amount (BT-
L24: 137) is 2.
L25: //cac:InvoiceLine/cac:AllowanceChar
L26: ge[cbc:ChargeIndicator = false()]
L27: / ubl:Invoice / cac:InvoiceLine / cac:AllowanceCharge /
L28: cbc:BaseAmount
L29: BR-DEC-27
L30: The allowed maximum number of decimals for
L31: the Invoice line charge amount (BT-141) is 2.
L32: //cac:InvoiceLine/cac:AllowanceChar
L33: ge[cbc:ChargeIndicator = true()]
L34: / ubl:Invoice / cac:InvoiceLine / cac:AllowanceCharge /
L35: cbc:Amount
L36: BR-DEC-28
L37: The allowed maximum number of decimals for
L38: the Invoice line charge base amount (BT-142) is
L39: 2.
L40: //cac:InvoiceLine/cac:AllowanceChar
L41: ge[cbc:ChargeIndicator = true()]
L42: / ubl:Invoice / cac:InvoiceLine / cac:AllowanceCharge /
L43: cbc:BaseAmount
L44: 13.3 KSA Specific Rules
L45: 13.3.1 KSA - business rules (BR-KSA)
L46: Rule
L47: Message
L48: Context
L49: Usage
L50: BR-KSA-03
L51: The invoice must contain a unique
L52: identifier (“UUID”) (KSA-1) given
L53: by the machine that issued the
L54: document (unique message
L55: identifier for interchange
L56: process). This value must contain
L57: only letters, digits, and dashes.
L58: (Note: In Windows OS UUIDs are
L59: referred to by the term GUID.)
L60: ubl:Invoice
L61: / ubl:Invoice / cbc:UUID
L62: BR-KSA-04
L63: The document issue date (BT-2)
L64: must be less or equal to the
L65: current date.
L66: ubl:Invoice
L67: / ubl:Invoice / cbc:IssueDate
```

### Page 48

```text
L1: Version 1.2
L2: 48 / 72
L3: BR-KSA-05
L4: The invoice type code (BT-3) must
L5: be equal to one of value from the
L6: subset of UN/CEFACT code list
L7: 1001, D.16B agreed for KSA
L8: electronic invoices. Please refer
L9: paragraph 11.2.1 of XML
L10: implementation Standards.
L11: /ubl:Invoice
L12: / ubl:Invoice / cbc:InvoiceTypeCode
L13: BR-KSA-06
L14: The invoice transaction code
L15: (KSA-2) must exist and respect the
L16: following structure:
L17: NNPNESB
L18: where
L19: NN (positions 1 and 2) = invoice
L20: subtype:
L21: - 01 for tax invoice
L22: - 02 for simplified tax invoice
L23: P (position 3) = 3rd Party invoice
L24: transaction, 0 for false, 1 for true
L25: N (position 4) = Nominal invoice
L26: transaction, 0 for false, 1 for true
L27: E (position 5) = Exports invoice
L28: transaction, 0 for false, 1 for true
L29: S (position 6) = Summary invoice
L30: transaction, 0 for false, 1 for true
L31: B (position 7) = Self billed invoice
L32: ubl:Invoice
L33: / ubl:Invoice / cbc:InvoiceTypeCode /@name
L34: BR-KSA-07
L35: Self-billing is not allowed (KSA-2,
L36: position 7 cannot be "1") for
L37: export invoices (KSA-2, position 5
L38: = 1).
L39: ubl:Invoice
L40: / ubl:Invoice / cbc:InvoiceTypeCode /@name
L41: BR-KSA-08
L42: The seller identification (BT-29)
L43: must exist only once with one of
L44: the scheme ID (BT-29-1) (CRN,
L45: MOM, MLS, 700, SAG, OTH) and
L46: must contain only alphanumeric
L47: characters.
L48: ubl:Invoice
L49: / ubl:Invoice / cac:AccountingSellerParty / cac:Party / cac:PartyIdentification / cbc:ID
L50: / ubl:Invoice / cac:AccountingSellerParty / cac:Party / cac:PartyIdentification / cbc:ID
L51: /@schemeID
```

### Page 49

```text
L1: Version 1.2
L2: 49 / 72
L3: - Commercial Registration number
L4: with "CRN" as schemeID
L5: - MOMRAH license with "MOM"
L6: as schemeID
L7: - MHRSD license with "MLS" as
L8: schemeID
L9: - 700 Number with "700" as
L10: schemeID
L11: - MISA license with "SAG" as
L12: schemeID
L13: - Other OD with "OTH" as
L14: schemeID
L15: In case of multiple commercial
L16: registrations, the seller should fill
L17: the commercial registration of the
L18: branch in respect of which the Tax
L19: Invoice is being issued. In case
L20: multiple IDs exist then one of the
L21: above must be entered following
L22: the sequence specified above
L23: BR-KSA-09
L24: Seller address must contain street
L25: name (BT-35), building number
L26: (KSA-17), postal code (BT-38), city
L27: (BT-37), District (KSA-3), country
L28: code (BT-40).
L29: For more information please
L30: access this link:
L31: https://splonline.com.sa/en/national-
L32: address-1/
L33: ubl:Invoice
L34: / ubl:Invoice / cac:AccountingSupplierParty / cac:Party / cac:PostalAddress /
L35: cbc:StreetName
L36: / ubl:Invoice / cac:AccountingSupplierParty / cac:Party / cac:PostalAddress /
L37: cbc:BuildingNumber
L38: cac:AccountingSupplierParty / cac:Party / cac:PostalAddress / ubl:Invoice /
L39: cbc:CityName
L40: / ubl:Invoice / cac:AccountingSupplierParty / cac:Party / cac:PostalAddress /
L41: cbc:PostalZone
L42: cac:AccountingSupplierParty / cac:Party / cac:PostalAddress / ubl:Invoice /
L43: cbc:CitySubdivisionName
L44: cac:AccountingSupplierParty / cac:Party / cac:PostalAddress / ubl:Invoice /
L45: cac:Country / cbc:IdentificationCode
```

### Page 50

```text
L1: Version 1.2
L2: 50 / 72
L3: BR-KSA-10
L4: Buyer address must contain a
L5: street (BT-50), city (BT-52),
L6: country code (BT-55). This rule
L7: does not apply on the simplified
L8: tax invoices and associated credit
L9: notes and debit notes (KSA-2,
L10: position 1 and 2 = 02).
L11: ubl:Invoice
L12: / ubl:Invoice / cac:AccountingCustomerParty / cac:Party / cac:PostalAddress /
L13: cbc:StreetName
L14: / ubl:Invoice / cac:AccountingCustomerParty / cac:Party / cac:PostalAddress /
L15: ubl:Invoice / cbc:CityName
L16: / ubl:Invoice / cac:AccountingCustomerParty / cac:Party / cac:PostalAddress /
L17: cac:Country / cbc:IdentificationCode
L18: BR-KSA-11
L19: An Invoice line (BG-25) where the
L20: VAT category code (BT-151) is
L21: "Not subject to VAT", an invoiced
L22: item VAT rate (BT-152) shall be 0
L23: (zero), if exist.
L24: cac:InvoiceLine/cac:ItemIte
L25: m/cac:ClassifiedTaxCategory
L26: [normalize-space(cbc:ID) =
L27: 'O'][cac:TaxScheme/normaliz
L28: e-space(upper-
L29: case(cbc:ID))='VAT']
L30: / ubl:Invoice / cac:InvoiceLine / cac:Item / cac:ClassifiedTaxCategory / cbc:Percent
L31: BR-KSA-12
L32: A Document level allowance (BG-
L33: 20) where VAT category code (BT-
L34: 95) is "Not subject to VAT", a
L35: Document level allowance VAT
L36: rate (BT-96) shall be 0 (Zero), if
L37: exist.
L38: cac:AllowanceCharge[cbc:Ch
L39: argeIndicator=false()]/cac:Ta
L40: xCategory[normalize-
L41: space(cbc:ID)='O'][cac:TaxSc
L42: heme/normalize-
L43: space(upper-
L44: case(cbc:ID))='VAT']
L45: / ubl:Invoice / cac:AllowanceCharge / cac:TaxCategory / cbc:Percent
L46: BR-KSA-13
L47: A Document level charge (BG-21)
L48: where the VAT category code (BT-
L49: 102) is "Not subject to VAT", a
L50: Document level charge VAT rate
L51: (BT-103) shall be 0 (zero), if exist.
L52: cac:AllowanceCharge[cbc:Ch
L53: argeIndicator=true()]/cac:Ta
L54: xCategory[normalize-
L55: space(cbc:ID)='O'][cac:TaxSc
L56: heme/normalize-
L57: space(upper-
L58: case(cbc:ID))='VAT']
L59: ubl:Invoice / cac:AllowanceCharge / cac:TaxCategory / cbc:Percent
L60: BR-KSA-14
L61: The buyer identification (BT-46),
L62: required only if buyer is not VAT
L63: registered, then the buyer
L64: identification (BT-46) must be
L65: provided with one of the scheme
L66: IDs (BT-46-1) (TIN, CRN, MOM,
L67: MLS, 700, SAG, NAT, GCC, IQA,
L68: ubl:Invoice
L69: / ubl:Invoice / cac:AccountingCustomerParty / cac:Party / cac:PartyIdentification /
L70: cbc:ID
L71: / ubl:Invoice / cac:AccountingCustomerParty / cac:Party / cac:PartyIdentification /
L72: cbc:ID /@schemeID
```

### Page 51

```text
L1: Version 1.2
L2: 51 / 72
L3: OTH) and must contain only
L4: alphanumeric characters.
L5: - Tax Identification Number "TIN"
L6: as schemeID
L7: - Commercial registration number
L8: with "CRN" as schemeID
L9: - MOMRAH license with "MOM"
L10: as schemeID
L11: - MHRSD license with "MLS" as
L12: schemeID
L13: - 700 Number with "700" as
L14: schemeID
L15: - MISA license with "SAG" as
L16: schemeID
L17: - National ID with "NAT" as
L18: schemeID
L19: - GCC ID with "GCC" as schemeID
L20: - Iqama Number with "IQA" as
L21: schemeID
L22: - Passport ID with "PAS" as
L23: schemeID
L24: - Other ID with "OTH" as
L25: schemeID
L26: In case of multiple commercial
L27: registrations, the seller should fill
L28: the commercial registration of the
L29: branch in respect of which the Tax
L30: Invoice is being issued. In case
L31: multiple IDs exist then one of the
L32: above must be entered following
L33: the sequence specified above
```

### Page 52

```text
L1: Version 1.2
L2: 52 / 72
L3: BR-KSA-15
L4: The tax invoice ((invoice type
L5: code (BT-30) = 388) & (invoice
L6: transaction code (KSA-2) has “01”
L7: as first 2 digits)) must contain the
L8: supply date (KSA-5).
L9: ubl:Invoice
L10: / ubl:Invoice / cac:Delivery / cbc:ActualDeliveryDate
L11: BR-KSA-16
L12: Payment means code (BT-81) in
L13: an invoice exist, then it must
L14: contain one of the values from
L15: subset of UNTDID 4461 code list
L16: ubl:Invoice
L17: / ubl:Invoice / cac:PaymentMeans / cbc:PaymentMeansCode
L18: BR-KSA-17
L19: Debit and credit note (invoice
L20: type code (BT-3) is equal to 383 or
L21: 381) must contain the reason
L22: (KSA-10) for this invoice type
L23: issuing.
L24: ubl:Invoice
L25: / ubl:Invoice / cac:PaymentMeans / cbc:InstructionNote
L26: BR-KSA-18
L27: VAT category code must contain
L28: one of the values (S, Z, E, O).
L29: ubl:Invoice
L30: / ubl:Invoice / cac:AllowanceCharge / cac:TaxCategory / cbc:ID
L31: / ubl:Invoice / cac:TaxTotal / cac:TaxSubtotal / cbc:TaxAmount / cac:TaxCategory /
L32: cbc:ID
L33: / ubl:Invoice / cac:InvoiceLine / cac:Item / cac:ClassifiedTaxCategory / cbc:ID
L34: / ubl:Invoice / cac:InvoiceLine / cac:TaxTotal / cac:TaxSubtotal / cac:TaxCategory /
L35: cbc:ID
L36: BR-KSA-19
L37: Each Document level charge (BG-
L38: 21) shall have a code for the
L39: reason for document level charge
L40: (BT-105).
L41: /ubl:Invoice/cac:AllowanceC
L42: harge[cbc:ChargeIndicator =
L43: true()]
L44: / ubl:Invoice / cac:AllowanceCharge / cbc:AllowanceChargeReasonCode
L45: BR-KSA-20
L46: Each Invoice line charge (BG-28)
L47: shall have a code for the reason
L48: for invoice line charge (BT-145).
L49: /ubl:Invoice/cac:InvoiceLine/
L50: cac:AllowanceCharge[cbc:Ch
L51: argeIndicator = true()]
L52: / ubl:Invoice / cac:InvoiceLine / cac:AllowanceCharge /
L53: cbc:AllowanceChargeReasonCode
L54: BR-KSA-21
L55: Each Document level charge (BG-
L56: 21) shall have a Reason for
L57: document level charge (BT-104).
L58: /ubl:Invoice/cac:AllowanceC
L59: harge[cbc:ChargeIndicator =
L60: true()]
L61: / ubl:Invoice / cac:AllowanceCharge / cbc:AllowanceChargeReason
```

### Page 53

```text
L1: Version 1.2
L2: 53 / 72
L3: BR-KSA-22
L4: Each Invoice line charge (BG-28)
L5: shall have a Reason for invoice
L6: line charge (BT-144).
L7: /ubl:Invoice/cac:InvoiceLine/
L8: cac:AllowanceCharge[cbc:Ch
L9: argeIndicator = true()]
L10: / ubl:Invoice / cac:InvoiceLine / cac:AllowanceCharge / cbc:AllowanceChargeReason
L11: BR-KSA-23
L12: A VAT breakdown (BG-23) with
L13: VAT Category code (BT-118)
L14: "Exempt from VAT" shall have a
L15: VAT exemption reason code (BT-
L16: 121).
L17: cac:TaxTotal/cac:TaxSubtotal
L18: /cac:TaxCategory[normalize-
L19: space(cbc:ID) =
L20: 'E'][cac:TaxScheme/normaliz
L21: e-space(upper-
L22: case(cbc:ID))='VAT']
L23: / ubl:Invoice / cac:TaxTotal / cac:TaxSubtotal / cac:TaxCategory /
L24: cbc:TaxExemptionReasonCode
L25: BR-KSA-24
L26: A VAT breakdown (BG-23) with
L27: VAT Category code (BT-118) "Not
L28: subject to VAT" shall have a VAT
L29: exception reason code (BT-121).
L30: cac:TaxTotal/cac:TaxSubtotal
L31: /cac:TaxCategory[normalize-
L32: space(cbc:ID) =
L33: 'O'][cac:TaxScheme/normaliz
L34: e-space(upper-
L35: case(cbc:ID))='VAT']
L36: / ubl:Invoice / cac:TaxTotal / cac:TaxSubtotal / cac:TaxCategory /
L37: cbc:TaxExemptionReasonCode
L38: BR-KSA-25
L39: If it is a simplified tax invoice or an
L40: associated credit note or a debit
L41: note (KSA-2, position 1 and 2 =
L42: 02) and the tax exemption reason
L43: code (BT-121) is equal with
L44: VATEX-SA-EDU or VATEX-SA-HEA,
L45: then buyer name (BT-44) is
L46: mandatory.
L47: ubl:invoiceinvoice
L48: / ubl:Invoice / cac:AccountingCustomerParty / cac:Party /  cac:PartyLegalEntity /
L49: cbc:RegistrationName
L50: BR-KSA-26
L51: If the invoice contains the
L52: previous invoice hash (KSA-13),
L53: this hash must be base64
L54: encoded SHA256.
L55: The hash shall be computed using
L56: the following method as
L57: described in the ds:transforms
L58: block in the XML Invoice
L59: Specifications:
L60: ubl:Invoice
L61: / ubl:Invoice / cac:AdditionalDocumentReference / cac:Attachment /
L62: cbc:EmbeddedDocumentBinaryObject
```

### Page 54

```text
L1: Version 1.2
L2: 54 / 72
L3: 1. Remove the
L4: <Invoice><ext:UBLExtensi
L5: ons/> block
L6: 2. Remove the
L7: <invoice><cac:Additional
L8: DocumentReference/>
L9: block where <cbc:ID/> =
L10: QR
L11: 3. Remove the
L12: <invoice><cac:Signature/>
L13: block
L14: 4. Canonicalize the Invoice
L15: using the C14N11
L16: standard
L17: 5. Hash the resulting string
L18: using SHA256 to a binary
L19: object
L20: 6. Base64 encode the binary
L21: object to generate the
L22: digest value
L23: For the first invoice, the previous
L24: invoice hash is
L25: "NWZlY2ViNjZmZmM4NmYzOGQ5
L26: NTI3ODZjNmQ2OTZjNzljMmRiYzIz
L27: OWRkNGU5MWI0NjcyOWQ3M2E
L28: yN2ZiNTdlOQ==", the equivalent
L29: for base64 encoded SHA256 of
L30: "0" (zero)) character.
L31: BR-KSA-27
L32: The document must contain aa
L33: QR code (KSA-14), and this code
L34: must be base64Binary.
L35: Please refer to the Security
L36: Features Implementation
L37: Standards for more details.
L38: ubl:Invoice
L39: / ubl:Invoice / cac:AdditionalDocumentReference / cac:Attachment /
L40: cbc:EmbeddedDocumentBinaryObject
```

### Page 55

```text
L1: Version 1.2
L2: 55 / 72
L3: BR-KSA-28
L4: If the cryptographic stamp (KSA-
L5: 15) exists in the invoice, this
L6: cryptographic stamp (KSA-15)
L7: must contain the exact
L8: “urn:oasis:names:specification:ubl
L9: :signature:1” value for signature
L10: information ID.
L11: ubl:Invoice
L12: / ubl:Invoice / cac:Signature
L13: BR-KSA-29
L14: If the cryptographic stamp (KSA-
L15: 15) exists in the invoice, this
L16: cryptographic stamp (KSA-15)
L17: must contain the exact
L18: “urn:oasis:names:specification:ubl
L19: :signature:Invoice” value for
L20: referenced signature ID and
L21: signature ID.
L22: ubl:Invoice
L23: / ubl:Invoice / cac:Signature
L24: BR-KSA-30
L25: The document cryptographic
L26: stamp (KSA-15) must contain the
L27: exact
L28: “urn:oasis:names:specification:ubl
L29: :dsig:enveloped:xades” value for
L30: signature method.
L31: ubl:Invoice
L32: / ubl:Invoice / cac:SignatureSignature
L33: BR-KSA-31
L34: For simplified tax invoices and
L35: associated credit notes and debit
L36: notes  (KSA-2, position 1 and 2 =
L37: 02),  only the following are
L38: accepted:
L39: ● third party (KSA-2,
L40: position 3 = 1),
L41: ● nominal supply (KSA-2,
L42: position 4 = 1) and
L43: summary transactions (KSA-2,,
L44: position 6 = 1)
L45: ubl:Invoice
L46: / ubl:Invoice / cbc:InvoiceTypeCode / @name
L47: BR-KSA-33
L48: Each invoice must have an invoice
L49: counter value (KSA-16).
L50: ubl:Invoice
L51: / ubl:Invoice / cac:AdditionalDocumentReferene / cbc: UUID
```

### Page 56

```text
L1: Version 1.2
L2: 56 / 72
L3: BR-KSA-34
L4: The invoice counter value (KSA-
L5: 16) contains only digits.
L6: ubl:Invoice
L7: / ubl:Invoice / cac:AdditionalDocumentReferene / cbc: UUID
L8: BR-KSA-35
L9: If the invoice contains a supply
L10: end date (KSA-24), then the
L11: invoice must contain a supply
L12: date (KSA-5).
L13: ubl:Invoice
L14: / ubl:Invoice / cac:Delivery / cbc:LatestDeliveryDate
L15: BR-KSA-36
L16: If the invoice contains a supply
L17: end date (KSA-24), then this date
L18: must be greater than or equal to
L19: the supply date (KSA-5).
L20: ubl:Invoice
L21: / ubl:Invoice / cac:Delivery / cbc:LatestDeliveryDate
L22: BR-KSA-37
L23: The seller address building
L24: number must contain 4 digits.
L25: ubl:Invoice
L26: / ubl:Invoice / cac:AccountingSupplierParty / cac:Party / cac:PostalAddress /
L27: cbc:BuildingNumber
L28: BR-KSA-39
L29: The invoice must contain the
L30: seller VAT registration number or
L31: seller group VAT number (BT-31).
L32: ubl:Invoice
L33: / ubl:Invoice / cac:AccountingSupplierParty / cac:Party / cac:PartyTaxScheme /
L34: cbc:CompanyID
L35: BR-KSA-40
L36: If it exists in the invoice, the seller
L37: VAT registration number or the
L38: seller group VAT registration
L39: number  (BT-31) must contain 15
L40: digits. The first and the last digits
L41: are “3”.
L42: ubl:Invoice
L43: / ubl:Invoice / cac:AccountingSupplierParty / cac:Party / cac:PartyTaxScheme /
L44: cbc:CompanyID
L45: BR-KSA-42
L46: The buyer name (BT-44) must be
L47: present in the tax invoice and
L48: associated credit notes and debit
L49: notes (KSA-2, position 1 and 2 =
L50: 01).
L51: ubl:Invoice
L52: / ubl:Invoice / cac:AccountingCustomerParty / cac:Party /  cac:PartyLegalEntity /
L53: cbc:RegistrationName
L54: BR-KSA-44
L55: If it exists in the invoice, and If it is
L56: not an export invoice (KSA-2,
L57: position 5 is false), the buyer VAT
L58: registration number or buyer
L59: group VAT registration number
L60: (BT-48) must contain 15 digits.
L61: The first digit and the last digit is
L62: “3”.
L63: ubl:Invoice
L64: / ubl:Invoice / cac:AccountingCustomerParty / cac:Party / cac:PartyTaxScheme /
L65: cbc:CompanyID
```

### Page 57

```text
L1: Version 1.2
L2: 57 / 72
L3: BR-KSA-46
L4: If it is an export invoice (KSA-2,
L5: position 5 is true), the buyer VAT
L6: registration number or buyer
L7: group VAT registration number
L8: (BT-48) must not exist in the
L9: invoice.
L10: ubl:Invoice
L11: / ubl:Invoice / cac:AccountingCustomerParty / cac:Party / cac:PartyTaxScheme /
L12: cbc:CompanyID
L13: BR-KSA-49
L14: If the tax exemption reason code
L15: (BT-121) is equal to VATEX-SA-
L16: EDU or VATEX-SA-HEA, then the
L17: other buyer ID (BT-46) is
L18: mandatory and must be national
L19: ID (BT-46-1 = NAT)
L20: ubl:Invoice
L21: / ubl:Invoice
L22: BR-KSA-51
L23: The line amount with VAT (KSA-
L24: 12) must be Invoice line net
L25: amount (BT-131) + Line VAT
L26: amount (KSA-11).
L27: ubl:Invoice
L28: / ubl:Invoice / cac:InvoiceLine / cac:TaxTotal / cbc:RoundingAmount
L29: BR-KSA-52
L30: The line VAT amount (KSA-11) is
L31: mandatory for tax invoice and
L32: associated credit notes and debit
L33: notes (KSA-2, position 1 and 2 =
L34: 01).
L35: ubl:Invoice
L36: / ubl:Invoice / cac:InvoiceLine / cac:TaxTotal / cbc:TaxAmount
L37: BR-KSA-53
L38: The line amount with VAT (KSA-
L39: 12) is mandatory for tax invoice
L40: and associated credit notes and
L41: debit notes (KSA-2, position 1 and
L42: 2 = 01).
L43: ubl:Invoice
L44: / ubl:Invoice / cac:InvoiceLine / cac:TaxTotal / cbc:RoundingAmount
L45: BR-KSA-56
L46: For credit notes ((BT-3) has the
L47: value of 381) and debit notes
L48: ((BT-3) has the value of 383), the
L49: billing reference ID (BT-25) is
L50: mandatory.
L51: ubl:Invoice
L52: / ubl:Invoice / cac:BillingReference / cac:InvoiceDocumentReference / cbc:ID
L53: BR-KSA-60
L54: Cryptographic stamp (KSA-15)
L55: must exist in simplified tax
L56: invoices and associated credit
L57: ubl:Invoice
L58: / ubl:Invoice / cac:Signature
```

### Page 58

```text
L1: Version 1.2
L2: 58 / 72
L3: notes and debit notes (KSA-2,
L4: position 1 and 2 = 02)
L5: BR-KSA-61
L6: Previous invoice hash (KSA-13)
L7: must exist in an invoice.
L8: ubl:Invoice
L9: / ubl:Invoice / cac:AdditionalDocumentReference / cac:Attachment /
L10: cbc:EmbeddedDocumentBinaryObject
L11: BR-KSA-63
L12: If the buyer country code (BT-55)
L13: is “SA”, then these fields are
L14: mandatory:
L15: street name (BT-50), building
L16: number (KSA-18), postal code (BT-
L17: 53), city (BT-52), District (KSA-4),
L18: country code (BT-55).
L19: For more information please
L20: access this link:
L21: https://splonline.com.sa/en/national-
L22: address-1/
L23: ubl:Invoice
L24: / ubl:Invoice / cac:AccountingCustomerParty / cac:Party / cac:PostalAddress /
L25: cbc:StreetName
L26: / ubl:Invoice / cac:AccountingCustomerParty / cac:Party / cac:PostalAddress /
L27: cbc:BuildingNumber
L28: / ubl:Invoice / cac:AccountingCustomerParty / cac:Party / cac:PostalAddress /
L29: cbc:CityName
L30: / ubl:Invoice / cac:AccountingCustomerParty / cac:Party / cac:PostalAddress /
L31: cbc:PostalZone
L32: / ubl:Invoice / cac:AccountingCustomerParty / cac:Party / cac:PostalAddress /
L33: cbc:CitySubdivisionName
L34: / ubl:Invoice / cac:AccountingCustomerParty / cac:Party / cac:PostalAddress  /
L35: cac:Country / cbc:IdentificationCode
L36: BR-KSA-66
L37: Seller postal code (BT-38) must be
L38: 5 digits.
L39: ubl:Invoice
L40: / ubl:Invoice / cac:AccountingSupplierParty / cac:Party / cac:PostalAddress /
L41: cbc:PostalZone
L42: BR-KSA-67
L43: If the buyer country code (BT-55)
L44: is “SA”, then the Buyer postal
L45: code (BT-53) must be 5 digits.
L46: ubl:Invoice
L47: / ubl:Invoice / cac:AccountingCustomerParty / cac:Party / cac:PostalAddress /
L48: cbc:PostalZone
L49: BR-KSA-68
L50: Tax currency code (BT-6) must
L51: exist in an invoice.
L52: ubl:Invoice
L53: / ubl:Invoice / cbc:TaxCurrencyCode
L54: BR-KSA-69
L55: A VAT breakdown (BG-23) with
L56: VAT Category code (BT-118) "Zero
L57: rated" shall have a VAT exception
L58: reason code (BT-121)
L59: cac:TaxTotal/cac:TaxSubtotal
L60: /cac:TaxCategory[normalize-
L61: space(cbc:ID) =
L62: 'Z'][cac:TaxScheme/normaliz
L63: e-space(upper-
L64: case(cbc:ID))='VAT']
L65: / ubl:Invoice / cac:TaxTotal / cac:TaxSubtotal / cac:TaxCategory /
L66: cbc:TaxExemptionReasonCode
L67: BR-KSA-70
L68: The invoice must contain an
L69: Invoice issue times (KSA-25) This
L70: value will be in the format:
L71: hh:mm:ss for time expressed in
L72: AST or hh:mm:ssZ for time
L73: expressed in UTC.
L74: ubl:Invoice
L75: / ubl:Invoice / cbc:IssueTime
```

### Page 59

```text
L1: Version 1.2
L2: 59 / 72
L3: (eg 19:20:30)
L4: BR-KSA-71
L5: If the Invoice is a simplified
L6: invoice type and is a summary
L7: invoice (KSA-2, position 1 and 2 =
L8: 02, position 6 = 1), then the buyer
L9: name must be present
L10: ubl:Invoice
L11: / ubl:Invoice / cac:AccountingCustomerParty / cac:Party /  cac:PartyLegalEntity /
L12: cbc:RegistrationName
L13: BR-KSA-72
L14: If the Invoice is a simplified
L15: invoice type and is a summary
L16: invoice (KSA-2, position 1 and 2 =
L17: 02, position 6 = 1), then a supply
L18: date (KSA-5) and supply end date
L19: (KSA-24) must be present
L20: ubl:Invoice
L21: / ubl:Invoice / cac:Delivery / cbc:ActualDeliveryDate
L22: / ubl:Invoice / cac:Delivery / cbc:LatestDeliveryDate
L23: BR-KSA-73
L24: If Pre-Paid amount (BT-113) is
L25: provided, then the following data
L26: is mandatory to provide as
L27: additional invoice line(s) –
L28: •
L29: Prepayment ID (KSA-26) –
L30: Sequential invoice number (BT-
L31: 1) of the prepayment invoice(s)
L32: •
L33: Prepayment Issue Date (KSA-
L34: 28) – Issue date (BT-2) of the
L35: prepayment invoice(s)
L36: •
L37: Prepayment Issue Time (KSA-
L38: 29) – Issue time (KSA-25) of the
L39: prepayment invoice(s)
L40: •
L41: Prepayment Document Type
L42: Code (KSA-30) – Invoice type
L43: code (BT-3) must be 386
L44: cac:InvoiceLine
L45: / ubl:Invoice /cac:InvoiceLine/cac:DocumentReference/cbc:ID
L46: / ubl:Invoice /cac:InvoiceLine/cac:DocumentReference/cbc:IssueDate
L47: / ubl:Invoice /cac:InvoiceLine/cac:DocumentReference/cbc:IssueTime
L48: / ubl:Invoice /cac:InvoiceLine/cac:DocumentReference/cbc:DocumentTypeCode
L49: BR-KSA-74
L50: Prepayment Document Type Code
L51: (KSA-30) for the Invoice line
L52: document reference must be
L53: ‘386’.
L54: cac:InvoiceLine
L55: / ubl:Invoice /cac:InvoiceLine/cac:DocumentReference/cbc:DocumentTypeCode
L56: BR-KSA-75
L57: If Prepayment Document Type
L58: code (KSA-30) is provided in an
L59: Invoice Line, then the following
L60: cac:InvoiceLine
L61: / ubl:Invoice /cac:InvoiceLine/cac:TaxTotal/cac:TaxSubtotal/cbc:TaxableAmount
L62: / ubl:Invoice /cac:InvoiceLine/cac:TaxTotal/cac:TaxSubtotal/cbc:TaxAmount
L63: / ubl:Invoice /cac:InvoiceLine/cac:TaxTotal/cac:TaxSubtotal/cac:TaxCategory/ cbc:ID
```

### Page 60

```text
L1: Version 1.2
L2: 60 / 72
L3: data is mandatory to provide in
L4: that invoice line –
L5: •
L6: Prepayment VAT category
L7: Taxable Amount (KSA-31)
L8: – Sum total of taxable
L9: amounts subject to
L10: specific VAT Category
L11: code of the prepayment
L12: invoice(s)
L13: •
L14: Prepayment VAT Category
L15: Tax Amount (KSA-32) –
L16: Sum total of tax amounts
L17: subject to specific VAT
L18: Category code of the
L19: prepayment invoice(s)
L20: •
L21: Prepayment VAT category
L22: code (KSA-33) – the VAT
L23: category code of the
L24: associated Prepayment
L25: invoice(s).
L26: •
L27: Prepayment VAT rate
L28: (KSA-34) – VAT rate of the
L29: specific VAT Category
L30: code of the prepayment
L31: invoice(s)
L32: / ubl:Invoice /cac:InvoiceLine/cac:TaxTotal/cac:TaxSubtotal/cac:TaxCategory /
L33: cbc:Percent
L34: BR-KSA-76
L35: An Invoice line (BG-25) where the
L36: Prepayment VAT category code
L37: (KSA-33) is "Zero rated" the
L38: Prepayment VAT rate (KSA-34)
L39: shall be 0 (zero).
L40: cac:InvoiceLine/cac:TaxTotal
L41: /cac:TaxSubtotal/cac:TaxCat
L42: egory/[normalize-
L43: space(cbc:ID) =
L44: 'Z'][cac:TaxScheme/normaliz
L45: e-space(upper-
L46: case(cbc:ID))='VAT']
L47: / ubl:Invoice /cac:InvoiceLine/cac:TaxTotal/cac:TaxSubtotal/cac:TaxCategory /
L48: cbc:Percent
L49: BR-KSA-77
L50: An Invoice line (BG-25) where the
L51: Prepayment VAT category code
L52: (KSA-33) is "Exempt from VAT"
L53: cac:InvoiceLine/cac:TaxTotal
L54: /cac:TaxSubtotal/cac:TaxCat
L55: egory/[normalize-
L56: / ubl:Invoice /cac:InvoiceLine/cac:TaxTotal/cac:TaxSubtotal/cac:TaxCategory /
L57: cbc:Percent
```

### Page 61

```text
L1: Version 1.2
L2: 61 / 72
L3: the Prepayment VAT rate (KSA-34)
L4: shall be 0 (zero).
L5: space(cbc:ID) =
L6: 'E'][cac:TaxScheme/normaliz
L7: e-space(upper-
L8: case(cbc:ID))='VAT']
L9: BR-KSA-78
L10: An Invoice line (BG-25) where the
L11: Prepayment VAT category code
L12: (KSA-33) is "Not subject to VAT"
L13: the Prepayment VAT rate (KSA-34)
L14: shall be 0 (zero).
L15: cac:InvoiceLine/cac:TaxTotal
L16: /cac:TaxSubtotal/cac:TaxCat
L17: egory/[normalize-
L18: space(cbc:ID) =
L19: 'O'][cac:TaxScheme/normaliz
L20: e-space(upper-
L21: case(cbc:ID))='VAT']
L22: / ubl:Invoice /cac:InvoiceLine/cac:TaxTotal/cac:TaxSubtotal/cac:TaxCategory /
L23: cbc:Percent
L24: BR-KSA-79
L25: The Prepayment VAT Category
L26: Tax Amount (KSA-32) must be
L27: Prepayment VAT category Taxable
L28: Amount (KSA-31) x Prepayment
L29: VAT rate (KSA-34) /100.
L30: cac:InvoiceLine
L31: / ubl:Invoice /cac:InvoiceLine/cac:TaxTotal/cac:TaxSubtotal/cbc:TaxAmount
L32: BR-KSA-80
L33: If Pre-Paid amount (BT-113) is
L34: provided then the Pre-Paid
L35: amount (BT-113) must equal to
L36: the sum total of the Prepayment
L37: VAT category Taxable Amount
L38: (KSA-31) and Prepayment VAT
L39: Category Tax Amount (KSA-32)
L40: cbc:LineExtensionAmount
L41: / ubl:Invoice /cac:LegalMonetaryTotal / cbc:PrepaidAmount
L42: / ubl:Invoice/cac:InvoiceLine  / cbc:LineExtensionAmount
L43: cac:InvoiceLine / cac:TaxTotal / cbc:TaxAmount
L44: BR-KSA-81
L45: The other Buyer ID (BT-46) must
L46: present in the tax invoice and
L47: associated debit notes and credit
L48: notes (KSA-2, position 1 and 2 =
L49: 01), where the buyer VAT
L50: registration number or buyer
L51: group VAT registration number
L52: (BT-48) is not provided.
L53: ubl:Invoice
L54: / ubl:Invoice / cac:AccountingCustomerParty / cac:Party / cac:PartyIdentification /
L55: cbc:ID
L56: BR-KSA-82
L57: An Invoice line (BG-25) where
L58: Prepayment Document Type Code
L59: (KSA-30) is provided, then Item
L60: net price (BT-146); Invoice line
L61: ubl:Invoice
L62: / ubl:Invoice / cac:InvoiceLine / cac:Price / cbc:PriceAmount
L63: / ubl:Invoice / cac:InvoiceLine / cac:AllowanceCharge / cbc:Amount
L64: / ubl:Invoice / cac:InvoiceLine / cbc:LineExtensionAmount
L65: / ubl:Invoice / cac:InvoiceLine / cac:TaxTotal / cbc:TaxAmount
```

### Page 62

```text
L1: Version 1.2
L2: 62 / 72
L3: allowance amount (BT-136);
L4: Invoice line charge amount (BT-
L5: 141); Item line net amount (BT-
L6: 131); line VAT amount (KSA-11);
L7: and line amount with VAT (KSA-
L8: 12) for that line shall be 0 (Zero),
L9: if exist.
L10: / ubl:Invoice / cac:InvoiceLine / cac:TaxTotal / cbc:RoundingAmount
L11: BR-KSA-83
L12: A VAT breakdown (BG-23) with
L13: VAT Category code (BT-118)
L14: 'Exempt from VAT' or 'Zero rated'
L15: or 'Not subject to VAT' shall have
L16: a VAT exemption (or exception
L17: reason text (BT-120) with one of
L18: the values from paragraph 11.2.4
L19: of XML implementation standards
L20: on Tax exemption (or exception)
L21: reason text - specific to Saudi
L22: Arabia.
L23: cbc:TaxExemptionReason
L24: / ubl:Invoice / cac:TaxTotal / cac:TaxSubtotal / cac:TaxCategory /
L25: cbc:TaxExemptionReason
L26: 13.3.2 KSA – decimals rules (BR-KSA-DEC)
L27: Rule
L28: Message
L29: Context
L30: Usage
L31: BR-KSA-DEC-
L32: 01
L33: The allowance
L34: percentage values (BT-94,
L35: BT-138) must be from
L36: 0.00 to 100.00, with
L37: maximum two decimal
L38: places.
L39: Only numerals are
L40: accepted, the percentage
L41: symbol (%) is not
L42: allowed.
L43: ubl:Invoice
L44: / ubl:Invoice / cac:AllowanceCharge / cbc:MultiplierFactorNumeric
L45: / ubl:Invoice / cac:InvoiceLine / cac:AllowanceCharge / cbc:MultiplierFactorNumeric
L46: BR-KSA-DEC-
L47: 02
L48: The VAT rates (BT-96, BT-
L49: 103, BT-119, BT-152, KSA-
L50: ubl:Invoice
L51: / ubl:Invoice / cac:AllowanceCharge / cac:TaxCategory / cbc:Percent
```

### Page 63

```text
L1: Version 1.2
L2: 63 / 72
L3: 34) must be from 0.00 to
L4: 100.00, with maximum
L5: two decimals.
L6: Only numerals are
L7: accepted, the percentage
L8: symbol (%) is not
L9: allowed.
L10: / ubl:Invoice / cac:TaxTotal / cac:TaxSubtotal / cbc:TaxAmount / cac:TaxCategory /
L11: cbc:Percent
L12: / ubl:Invoice / cac:InvoiceLine / cac:Item / cac:ClassifiedTaxCategory / cbc:Percent
L13: / ubl:Invoice / cac:InvoiceLine/cac:TaxTotal/cac:TaxSubtotal/cac:TaxCategory /
L14: cbc:Percent
L15: BR-KSA-DEC-
L16: 03
L17: VAT amount at line level
L18: (KSA-11) must have a
L19: maximum two decimals.
L20: ubl:Invoice
L21: / ubl:Invoice / cac:InvoiceLine / cac:TaxTotal / cbc:TaxAmount
L22: BR-KSA-DEC-
L23: 04
L24: Amount with VAT at line
L25: level (KSA-12) must have
L26: a maximum two
L27: decimals.
L28: ubl:Invoice
L29: / ubl:Invoice / cac:InvoiceLine / cac:TaxTotal / cbc:RoundingTaxAmount
L30: BR-KSA-DEC-
L31: 06
L32: Prepayment VAT category
L33: Taxable Amount (KSA-31)
L34: and Prepayment VAT
L35: Category Tax Amount
L36: (KSA-32) must have a
L37: maximum two decimals.
L38: cac:InvoiceLine
L39: / ubl:Invoice / cac:InvoiceLine/cac:TaxTotal/cac:TaxSubtotal/cbc:TaxableAmount
L40: / ubl:Invoice / cac:InvoiceLine/cac:TaxTotal/cac:TaxSubtotal/cbc:TaxAmount
L41: 13.3.3 KSA – code list (BR-KSA-CL)
L42: Rule
L43: Message
L44: Context
L45: Usage
L46: BR-KSA-CL-
L47: 01
L48: Currency code (BT-5)
L49: must be according to ISO
L50: 4217:2015
L51: cbccbc:Amount | cbc:BaseAmount |
L52: cbc:PriceAmount | cbc:TaxAmount |
L53: cbc:TaxableAmount |
L54: cbc:LineExtensionAmount |
L55: cbc:TaxExclusiveAmount |
L56: cbc:TaxInclusiveAmount |
L57: cbc:AllowanceTotalAmount |
L58: cbc:ChargeTotalAmount |
L59: cbc:PrepaidAmount |
L60: / ubl:Invoice / cac:AllowanceCharge / cbc:Amount / @currencyID
L61: / ubl:Invoice / cac:AllowanceCharge / cbc:BaseAmount / @currencyID
L62: / ubl:Invoice / cac:TaxTotal / cbc:TaxAmount / @currencyID
L63: / ubl:Invoice / cac:TaxTotal / cac:TaxSubtotal / cbc:TaxableAmount / @currencyID
L64: / ubl:Invoice / cac:TaxTotal / cac:TaxSubtotal / cbc:TaxAmount / @currencyID
L65: / ubl:Invoice / cac:LegalMonetaryTotal / cbc:LineExtensionAmount / @currencyID
L66: / ubl:Invoice / cac:LegalMonetaryTotal / cbc:TaxExclusiveAmount / @currencyID
L67: / ubl:Invoice / cac:LegalMonetaryTotal / cbc:TaxInclusiveAmount / @currencyID
L68: / ubl:Invoice / cac:LegalMonetaryTotal / cbc:AllowanceTotalAmount / @currencyID
L69: / ubl:Invoice / cac:LegalMonetaryTotal / cbc:ChargeTotalAmount / @currencyID
```

### Page 64

```text
L1: Version 1.2
L2: 64 / 72
L3: cbc:PayableRoundingAmount |
L4: cbc:PayableAmount
L5: / ubl:Invoice / cac:LegalMonetaryTotal / cbc:PrepaidAmount / @currencyID
L6: / ubl:Invoice / cac:LegalMonetaryTotal / cbc:PayableRoundingAmount / @currencyID
L7: / ubl:Invoice / cac:LegalMonetaryTotal / cbc:PayableAmount / @currencyID
L8: / ubl:Invoice / cac:InvoiceLine / cbc:LineExtensionAmount / @currencyID
L9: / ubl:Invoice / cac:InvoiceLine / cac:AllowanceCharge / cbc:Amount / @currencyID
L10: / ubl:Invoice / cac:InvoiceLine / cac:AllowanceCharge / cbc:BaseAmount /
L11: @currencyID
L12: / ubl:Invoice / cac:InvoiceLine / cac:TaxTotal / cbc:TaxAmount @currencyID
L13: / ubl:Invoice / cac:InvoiceLine / cac:TaxTotal / cbc:RoundingAmount @@curencyID
L14: / ubl:Invoice / cac:InvoiceLine / cac:Price / cbc:PriceAmount / @currencyID
L15: / ubl:Invoice / cac:InvoiceLine / cac:Price / cac:AllowanceCharge / cbc:Amount /
L16: @currencyID
L17: / ubl:Invoice / cac:InvoiceLine / cac:Price / cac:AllowanceCharge / cbc:BaseAmount /
L18: @currencyID
L19: / ubl:Invoice / cac:InvoiceLine/cac:TaxTotal/ cac:TaxSubtotal/cbc:TaxableAmount/
L20: @currencyID
L21: / ubl:Invoice / cac:InvoiceLine/cac:TaxTotal/cac:TaxSubtotal/ cbc:TaxAmount/
L22: @currencyID
L23: BR-KSA-CL-
L24: 02
L25: All currencyID attributes
L26: (BT-5) must have the
L27: same value as the invoice
L28: currency code (BT-5),
L29: except for the invoice
L30: total VAT amount in
L31: accounting currency (BT-
L32: 111).
L33: cbc:Amount | cbc:BaseAmount |
L34: cbc:PriceAmount |
L35: cac:TaxTotal[cac:TaxSubtotal]/cbc:Ta
L36: xAmount | cbc:TaxableAmount |
L37: cbc:LineExtensionAmount |
L38: cbc:TaxExclusiveAmount |
L39: cbc:TaxInclusiveAmount |
L40: cbc:AllowanceTotalAmount |
L41: cbc:ChargeTotalAmount |
L42: cbc:PrepaidAmount |
L43: cbc:PayableRoundingAmount |
L44: cbc:PayableAmount
L45: / ubl:Invoice / cac:AllowanceCharge / cbc:Amount / @currencyID
L46: / ubl:Invoice / cac:AllowanceCharge / cbc:BaseAmount / @currencyID
L47: / ubl:Invoice / cac:TaxTotal / cbc:TaxAmount / @currencyID
L48: / ubl:Invoice / cac:TaxTotal / cac:TaxSubtotal / cbc:TaxableAmount / @currencyID
L49: / ubl:Invoice / cac:TaxTotal / cac:TaxSubtotal / cbc:TaxAmount / @currencyID
L50: / ubl:Invoice / cac:LegalMonetaryTotal / cbc:LineExtensionAmount / @currencyID
L51: / ubl:Invoice / cac:LegalMonetaryTotal / cbc:TaxExclusiveAmount / @currencyID
L52: / ubl:Invoice / cac:LegalMonetaryTotal / cbc:TaxInclusiveAmount / @currencyID
L53: / ubl:Invoice / cac:LegalMonetaryTotal / cbc:AllowanceTotalAmount / @currencyID
L54: / ubl:Invoice / cac:LegalMonetaryTotal / cbc:ChargeTotalAmount / @currencyID
L55: / ubl:Invoice / cac:LegalMonetaryTotal / cbc:PrepaidAmount / @currencyID
L56: / ubl:Invoice / cac:LegalMonetaryTotal / cbc:PayableRoundingAmount / @currencyID
L57: / ubl:Invoice / cac:LegalMonetaryTotal / cbc:PayableAmount / @currencyID
L58: / ubl:Invoice / cac:InvoiceLine / cbc:LineExtensionAmount / @currencyID
L59: / ubl:Invoice / cac:InvoiceLine / cac:AllowanceCharge / cbc:Amount / @currencyID
L60: / ubl:Invoice / cac:InvoiceLine / cac:AllowanceCharge / cbc:BaseAmount /
L61: @currencyID
L62: / ubl:Invoice / cac:InvoiceLine / cac:TaxTotal / cbc:TaxAmount @currencyID
```

### Page 65

```text
L1: Version 1.2
L2: 65 / 72
L3: / ubl:Invoice / cac:InvoiceLine / cac:TaxTotal / cbc:RoundingAmount @curencyID
L4: / ubl:Invoice / cac:InvoiceLine / cac:Price / cbc:PriceAmount / @currencyID
L5: / ubl:Invoice / cac:InvoiceLine / cac:Price / cac:AllowanceCharge / cbc:Amount /
L6: @currencyID
L7: / ubl:Invoice / cac:InvoiceLine / cac:Price / cac:AllowanceCharge / cbc:BaseAmount /
L8: @currencyID
L9: / ubl:Invoice / cac:InvoiceLine/cac:TaxTotal/ cac:TaxSubtotal/cbc:TaxableAmount/
L10: @currencyID
L11: / ubl:Invoice / cac:InvoiceLine/cac:TaxTotal/cac:TaxSubtotal/ cbc:TaxAmount/
L12: @currencyID
L13: BR-KSA-CL-
L14: 03
L15: Mime code must be
L16: according to subset of
L17: IANA code list.
L18: cbc:EmbeddedDocumentBinaryObje
L19: ct[@mimeCode]
L20: / ubl:Invoice / cac:AdditionalDocumentReference / cac:Attachment /
L21: cbc:EmbeddedDocumentBinaryObject / @mimeCode
L22: BR-KSA-CL-
L23: 04
L24: If VAT category Code (BT-
L25: 118) is 'Z', or 'E' or ‘O’,
L26: VAT exemption (or
L27: exception) reason code
L28: (BT-121) must exist with
L29: one of the values from
L30: paragraph 11.2.4 of XML
L31: implementation
L32: standards on Tax
L33: exemption (or exception)
L34: reason code - specific to
L35: Saudi Arabia.
L36: cbc:TaxExemptionReasonCode
L37: / ubl:Invoice / cac:TaxTotal / cac:TaxSubtotal / cac:TaxCategory /
L38: cbc:TaxExemptionReasonCode
L39: BR-KSA-CL-
L40: 06
L41: Code for the reason for
L42: document level charge
L43: (BT-105) and the code for
L44: the reason for invoice line
L45: charge (BT-145) MUST be
L46: coded using UNTDID 7161
L47: code list.
L48: https://unece.org/filead
L49: min/DAM/trade/untdid/d
L50: 16b/tred/tred7161.htm
L51: /ubl:Invoice/cac:InvoiceLine/cac:Allo
L52: wanceCharge[cbc:ChargeIndicator =
L53: true()]
L54: /ubl:Invoice/cac:AllowanceCharge[c
L55: bc:ChargeIndicator = true()]
L56: / ubl:Invoice / cac:InvoiceLine / cac:AllowanceCharge /
L57: cbc:AllowanceChargeReasonCode
L58: / ubl:Invoice / cac:AllowanceCharge / cbc:AllowanceChargeReasonCode
```

### Page 66

```text
L1: Version 1.2
L2: 66 / 72
L3: 13.3.4 KSA – EN16931 (BR-KSA-EN16931)
L4: Rule
L5: Message
L6: Context
L7: Usage
L8: BR-KSA-
L9: EN16931-01
L10: Business process (BT-23)
L11: must be “reporting:1.0”.
L12: ubl-invoice:Invoice
L13: / ubl:Invoice / cbc:ProfileID
L14: BR-KSA-
L15: EN16931-02
L16: VAT accounting currency
L17: code (BT-6) must be
L18: “SAR”
L19: cbc:TaxCurrencyCode
L20: / ubl:Invoice / cbc:TaxCurrencyCode
L21: BR-KSA-
L22: EN16931-03
L23: Allowance/Charge
L24: amount (BT-92, BT-99,
L25: BT-136, BT-141) must
L26: equal base amount (BT-
L27: 93, BT-100, BT-137, BT-
L28: 142) * percentage (BT-94,
L29: BT-101, BT-138, BT-143) /
L30: 100 if base amount and
L31: percentage exists.
L32: ubl-
L33: invoice:Invoice/cac:AllowanceCharge
L34: | ubl-
L35: invoice:Invoice/cac:InvoiceLine/cac:
L36: AllowanceCharge
L37: / ubl:Invoice / cac:AllowanceCharge / cbc:Amount
L38: / ubl:Invoice / cac:InvoiceLine / cac:AllowanceCharge / cbc:Amount
L39: BR-KSA-
L40: EN16931-04
L41: Allowance/Charge base
L42: amount (BT-93, BT-100,
L43: BT-137, BT-142) must be
L44: provided when
L45: allowance/charge
L46: percentage (BT-94, BT-
L47: 101, BT-138, BT-143) is
L48: provided.
L49: ubl-
L50: invoice:Invoice/cac:AllowanceCharge
L51: [cbc:MultiplierFactorNumeric and
L52: not(cbc:BaseAmount)] | ubl-
L53: invoice:Invoice/cac:InvoiceLine/cac:
L54: AllowanceCharge[cbc:MultiplierFact
L55: orNumeric and
L56: not(cbc:BaseAmount)]
L57: / ubl:Invoice / cac:AllowanceCharge / cbc:BaseAmount
L58: / ubl:Invoice / cac:InvoiceLine / cac:AllowanceCharge / cbc:BaseAmount
L59: BR-KSA-
L60: EN16931-05
L61: Allowance/Charge
L62: percentage (BT-94, BT-
L63: 101, BT-138, BT-143)
L64: must be provided when
L65: the allowance/charge
L66: base amount (BT-93, BT-
L67: 100, BT-137, BT-142) is
L68: provided.
L69: ubl-
L70: invoice:Invoice/cac:AllowanceCharge
L71: [not(cbc:MultiplierFactorNumeric)
L72: and cbc:BaseAmount] | ubl-
L73: invoice:Invoice/cac:InvoiceLine/cac:
L74: AllowanceCharge[not(cbc:Multiplier
L75: FactorNumeric) and
L76: cbc:BaseAmount]
L77: / ubl:Invoice / cac:AllowanceCharge / cbc:MultiplierFactorNumeric
L78: / ubl:Invoice / cac:InvoiceLine / cac:AllowanceCharge / cbc:MultiplierFactorNumeric
```

### Page 67

```text
L1: Version 1.2
L2: 67 / 72
L3: BR-KSA-
L4: EN16931-06
L5: Charge on price level (BG-
L6: 29) is allowed. The value
L7: of Indicator should be '
L8: True'.
L9: cac:Price/cac:AllowanceCharge
L10: / ubl:Invoice / cac:InvoiceLine / cac:Price / cac:AllowanceCharge / cbc:ChargeIndicator
L11: BR-KSA-
L12: EN16931-07
L13: Item net price (BT-146)
L14: must equal (Gross price
L15: (BT-148) - Allowance
L16: amount (BT-147)) when
L17: gross price is provided.
L18: cac:Price/cac:AllowanceCharge
L19: / ubl:Invoice / cac:InvoiceLine / cac:Price / cbc:PriceAmount
L20: BR-KSA-
L21: EN16931-08
L22: Only one tax total (BG-22)
L23: with tax subtotals must
L24: be provided.
L25: Refer to Calculation of
L26: VAT
L27: ubl-invoice:Invoice
L28: / ubl:Invoice / cac:TaxTotal / cac:TaxSubtotal
L29: BR-KSA-
L30: EN16931-09
L31: Only one tax total (BG-22)
L32: without tax subtotals
L33: must be provided when
L34: tax currency code is
L35: provided.
L36: ubl-invoice:Invoice
L37: / ubl:Invoice / cac:TaxTotal
L38: BR-KSA-
L39: EN16931-11
L40: Invoice line net amount
L41: (BT-131) must equal
L42: (Invoiced quantity (BT-
L43: 129) * (Item net price
L44: (BT-146) / item price base
L45: quantity (BT-149))) + Sum
L46: of invoice line charge
L47: amount (BT-141) - Sum of
L48: invoice line allowance
L49: amount (BT-136)
L50: cac:InvoiceLine
L51: / ubl:Invoice / cac:InvoiceLine / cbc:LineExtensionAmount
L52: BR-KSA-
L53: EN16931-12
L54: Base quantity (BT-149)
L55: must be a positive
L56: number above zero.
L57: cac:InvoiceLine
L58: / ubl:Invoice / cac:InvoiceLine / cac:Price / cbc:BaseQuantity
```

### Page 68

```text
L1: Version 1.2
L2: 68 / 72
L3: 13.3.5 KSA – formats (BR-KSA-F)
L4: Rule
L5: Message
L6: Context
L7: Usage
L8: BR-KSA-F-01
L9: A date MUST be formatted YYYY-MM-DD.
L10: cbc:IssueDate | cbc:DueDate |
L11: cbc:ActualDeliveryDate
L12: / ubl:Invoice / cbc:IssueDate
L13: / ubl:Invoice / cbc:DueDate
L14: / ubl:Invoice / cac:BillingReference /
L15: cac:InvoiceDocumentReference / cbc:IssueDate
L16: / ubl:Invoice / cac:Delivery / cbc:ActualDeliveryDate
L17: / ubl:Invoice / cac:InvoiceLine/cac:DocumentReference/
L18: cbc:IssueDate
L19: BR-KSA-F-02
L20: Allowance/Charge Indicator value MUST
L21: equal to 'false'/’True’ respectively
L22: ubl-invoice:Invoice/cac:AllowanceCharge |
L23: ubl-
L24: invoice:Invoice/cac:InvoiceLine/cac:Allowa
L25: nceCharge
L26: / ubl:Invoice / cac:AllowanceCharge / cbc:ChargeIndicator
L27: / ubl:Invoice / cac:InvoiceLine / cac:AllowanceCharge /
L28: cbc:ChargeIndicator
L29: BR-KSA-F-03
L30: Document MUST not contain empty
L31: elements.
L32: //*[not(*) and not(normalize-space())]
L33: -
L34: BR-KSA-F-04
L35: All the document amounts and quantities
L36: must be positive.
L37: ubl:Invoice
L38: / ubl:Invoice / cac:AllowanceCharge / cbc:Amount
L39: / ubl:Invoice / cac:AllowanceCharge / cbc:BaseAmount /
L40: ubl:Invoice / cac:TaxTotal / cbc:TaxAmount
L41: / ubl:Invoice / cac:TaxTotal / cac:TaxSubtotal /
L42: cbc:TaxableAmount
L43: / ubl:Invoice / cac:TaxTotal / cac:TaxSubtotal /
L44: cbc:TaxAmount
L45: / ubl:Invoice / cac:LegalMonetaryTotal /
L46: cbc:LineExtensionAmount
L47: / ubl:Invoice / cac:LegalMonetaryTotal /
L48: cbc:TaxExclusiveAmount
L49: / ubl:Invoice / cac:LegalMonetaryTotal /
L50: cbc:TaxInclusiveAmount
L51: / ubl:Invoice / cac:LegalMonetaryTotal /
L52: cbc:AllowanceTotalAmount
L53: / ubl:Invoice / cac:LegalMonetaryTotal /
L54: cbc:ChargeTotalAmount
L55: / ubl:Invoice / cac:LegalMonetaryTotal / cbc:PrepaidAmount
L56: / ubl:Invoice / cac:InvoiceLine / cbc:LineExtensionAmount
```

### Page 69

```text
L1: Version 1.2
L2: 69 / 72
L3: / ubl:Invoice / cac:InvoiceLine / cac:AllowanceCharge /
L4: cbc:Amount
L5: / ubl:Invoice / cac:InvoiceLine / cac:AllowanceCharge /
L6: cbc:BaseAmount
L7: / ubl:Invoice / cac:InvoiceLine / cac:TaxTotal /
L8: cbc:TaxAmount
L9: / ubl:Invoice / cac:InvoiceLine / cac:TaxTotal /
L10: cbc:RoundingAmount
L11: / ubl:Invoice / cac:InvoiceLine / cac:Price / cbc:PriceAmount
L12: / ubl:Invoice / cac:InvoiceLine / cac:Price /
L13: cac:AllowanceCharge / cbc:Amount
L14: / ubl:Invoice / cac:InvoiceLine / cac:Price /
L15: cac:AllowanceCharge / cbc:BaseAmount
L16: /ubl:Invoice / cac:InvoiceLine / cbc:InvoicedQuantity
L17: /ubl:Invoice /cac:InvoiceLine/cac:TaxTotal/cac:TaxSubtotal/
L18: cbc:TaxableAmount
L19: /ubl:Invoice /cac:InvoiceLine/cac:TaxTotal/cac:TaxSubtotal/
L20: cbc:TaxAmount
L21: BR-KSA-F-05
L22: Prepayment Issue Time (KSA-29) must be
L23: in the format: hh:mm:ss for time
L24: expressed in AST or hh:mm:ssZ for time
L25: expressed in UTC.
L26: (eg 19:20:30)
L27: cac:InvoiceLine
L28: /ubl:Invoice /cac:InvoiceLine/cac:DocumentReference/
L29: cbc:IssueTime
L30: BR-KSA-F-06
L31: Minimum & Maximum character limits
L32: should be maintained as per data
L33: dictionary for every data field
L34: ubl:Invoice
L35: / ubl:Invoice /  cbc:ID
L36: / ubl:Invoice /  cbc:Note
L37: / ubl:Invoice /  cac:OrderReference/cbc:ID
L38: / ubl:Invoice /  cac:BillingReference /
L39: cac:InvoiceDocumentReference / cbc:ID
L40: / ubl:Invoice /  cac:ContractDocumentReference / cbc:ID
L41: / ubl:Invoice /  cac:AccountingSupplierParty / cac:Party /
L42: cac:PostalAddress / cbc:StreetName
L43: / ubl:Invoice /  cac:AccountingSupplierParty / cac:Party /
L44: cac:PostalAddress / cbc:AdditionalStreetName
```

### Page 70

```text
L1: Version 1.2
L2: 70 / 72
L3: / ubl:Invoice /  cac:AccountingSupplierParty / cac:Party /
L4: cac:PostalAddress / cbc:CityName
L5: / ubl:Invoice /  cac:AccountingSupplierParty / cac:Party /
L6: cac:PostalAddress / cbc:CountrySubentity
L7: / ubl:Invoice /  cac:AccountingSupplierParty / cac:Party /
L8: cac:PostalAddress / cbc:CitySubdivisionName
L9: / ubl:Invoice /  cac:AccountingSupplierParty / cac:Party /
L10: cac:PartyLegalEntity / cbc:RegistrationName
L11: / ubl:Invoice /  cac:AccountingCustomerParty / cac:Party /
L12: cac:PostalAddress / cbc:StreetName
L13: / ubl:Invoice /  cac:AccountingCustomerParty / cac:Party /
L14: cac:PostalAddress / cbc:AdditionalStreetName
L15: / ubl:Invoice /  cac:AccountingCustomerParty / cac:Party /
L16: cac:PostalAddress / cbc:CityName
L17: / ubl:Invoice /  cac:AccountingCustomerParty / cac:Party /
L18: cac:PostalAddress / cbc:CountrySubentity
L19: / ubl:Invoice /  cac:AccountingCustomerParty / cac:Party /
L20: cac:PostalAddress / cbc:CitySubdivisionName
L21: / ubl:Invoice /  cac:AccountingCustomerParty / cac:Party /
L22: cac:PartyLegalEntity / cbc:RegistrationName
L23: / ubl:Invoice /  cac:PaymentMeans / cbc:InstructionNote
L24: / ubl:Invoice /  cac:PaymentMeans /
L25: cac:PayeeFinancialAccount / cbc:PaymentNote
L26: / ubl:Invoice /  cac:PaymentMeans /
L27: cac:PayeeFinancialAccount / cbc:ID
L28: / ubl:Invoice /  cac:TaxTotal / cac:TaxSubtotal
L29: /cac:TaxCategory / cbc:TaxExemptionReason
L30: / ubl:Invoice /  cac:InvoiceLine /  cbc:ID
L31: / ubl:Invoice /  cac:InvoiceLine / cbc:InvoicedQuantity @
L32: unitCode
L33: / ubl:Invoice /  cac:InvoiceLine / cac:Item / cbc:Name
L34: / ubl:Invoice /  cac:InvoiceLine /  cac:Item /
L35: cac:BuyersItemIdentification / cbc:ID
L36: / ubl:Invoice /  cac:InvoiceLine /  cac:Item /
L37: cac:SellersItemIdentification / cbc:ID
```

### Page 71

```text
L1: Version 1.2
L2: 71 / 72
L3: / ubl:Invoice /  cac:InvoiceLine /  cac:Item /
L4: cac:StandardItemIdentification / cbc:ID
L5: / ubl:Invoice /  cac:InvoiceLine / cac:Price / cbc:BaseQuantity
L6: @unitCode
L7: / ubl:Invoice / cac:AllowanceCharge /
L8: cbc:AllowanceChargeReason
L9: / ubl:Invoice / cac:InvoiceLine / cac:AllowanceCharge /
L10: cbc:AllowanceChargeReason
L11: 14 File Name Specification
L12: Electronic Invoice files shall be named according to the following convention:
L13: Seller Identification + ”_” + Date + ”T” + Time + ”_” + IRN.xml
L14: Where:
L15: Value
L16: Term ID
L17: Description
L18: Seller Identification  BT-31
L19: Seller VAT number
L20: Date
L21: BT-2
L22: Invoice issue date with dashes (“-“) removed
L23: Time
L24: KSA-25
L25: Invoice issue time with colons (“:”) removed
L26: Invoice number
L27: BT-1
L28: Invoice number with all non-alphanumeric characters replaced by a dash (“-“)
L29: Example:
L30: 3xxxxxxxxx1xxx3_20210526T132400_2021-05-26-23555.xml
```

### Page 72

```text
L1: Version 1.2
L2: 72 / 72
L3: 15 QR code specifications
L4: See Security Features Implementation Standards.
L5: 16 Electronic signature specifications
L6: See Security Features Implementation Standards.
```

## SA-ZATCA-DICTIONARY — E-Invoice Data Dictionary (19 May 2023)

Original: <https://zatca.gov.sa/ar/E-Invoicing/SystemsDevelopers/Documents/20230519_EInvoice_Data_Dictionary%20vF.xlsx>

### Page 1

```text
L1: Worksheet: Introduction
L2: Dimensions: 225 rows x 24 columns; state=visible
L3: All nonempty stored cells follow; omitted coordinates within these dimensions are blank. Formula text is not recalculated.
L4: B5 = "Zakat, Tax and Customs Authority (ZATCA)"
L5: B7 = "Electronic Invoice Data Dictionary to the E-Invoicing resolution dated 2023-05-19"
L6: B9 = "Version"
L7: C9 = "Date"
L8: D9 = "Updates"
L9: B10 = "1.0"
L10: C10 = "2021-05-28"
L11: B11 = "1.1"
L12: C11 = "2022-06-24"
L13: D11 = "Amendments on the business terms and its associated information"
L14: B12 = "1.2"
L15: C12 = "2023-05-19"
L16: D12 = "The summary of changes: \n- Included the charges specification (Optional to be used, only if charges are currently implemented on existing ERP solutions) \n- Include new
L17: functionality of Advanced payment specifications (required to be used if invoice was raised upon recieving advanced payment which has to be adjusted from a subsequent invoice)\n-
L18: Enhancements and simplifications\n- Alignment across e-invoicing documents\n\nExisting integrations DO NOT need to be amended in order to be successfully validated. All the changes
L19: are further enhancements and additional functionalities."
L20: B15 = "Data dictionary details"
L21: B16 = "Column"
L22: C16 = "Details"
L23: B17 = "A"
L24: C17 = "Business Term Name"
L25: B18 = "B"
L26: C18 = "Describes the business term"
L27: B19 = "C"
L28: C19 = "Mapping the business term with the e-invoicing resolution fields in annex (2)"
L29: B20 = "D"
L30: C20 = "ZATCA E-invoice Category"
L31: B21 = "E-F"
L32: C21 = "Business term group and ID in ISO CEN/EN 16931:2017 standard. The terms that are not in ISO CEN/EN 16931:2017 standard receives:\n- no group ID\n- a KSA term ID (ex:
L33: KSA-1)\n"
L34: B22 = "H-J"
L35: C22 = "UBL specifications for each business term:\n- Invoice (/ubl:Invoice/) tag\n- tag cardinality\n- data type\n"
L36: B23 = "L-M"
L37: C23 = "Business requirements and rules for each business term:\n- EN 16931 Rules\n- KSA specific rules\n"
L38: B24 = "O-U"
L39: C24 = "Saudi context for each business term:\n- status for each invoice type\n- specific format if it is the case\n"
L40: B25 = "V-W"
L41: C25 = "- Visibility on Invoice for Tax invoices and associated credit and debit notes\n- Visibility on human readable formats for Simplified Tax invoices and associated credit and
L42: debit notes\n"
L43: B26 = "Y-AA"
L44: C26 = "Field Characters Limits "
L45: B27 = "AB"
L46: C27 = "Example for each business term"
L47: Merged cells: B15:I15 C16:I16 C17:I17 C18:I18 C19:I19 C20:I20 C21:I21 C22:I22 C23:I23 C24:I24 C25:I25 C26:I26 C27:I27 D9:H9 D10:H10 D11:H11 D12:H12
```

### Page 2

```text
L1: Worksheet: Data dictionary
L2: Dimensions: 154 rows x 28 columns; state=visible
L3: All nonempty stored cells follow; omitted coordinates within these dimensions are blank. Formula text is not recalculated.
L4: A1 = "Business term name"
L5: B1 = "Description"
L6: C1 = "Mapping with E Invoicing Resolution Annex 2"
L7: D1 = "ZATCA E-invoice Category"
L8: E1 = "Business term ID (EN 16931) / KSA term ID"
L9: H1 = "UBL specifications"
L10: L1 = "Business requirements and rules"
L11: O1 = "KSA context"
L12: V1 = "Visibility on Invoice for Tax invoices and associated credit and debit notes"
L13: W1 = "Visibility on human readable formats for Simplified Tax invoices and associated credit and debit notes"
L14: Y1 = "Field character limits"
L15: AB1 = "Example"
L16: L2 = "EN 16931 Rules"
L17: M2 = "KSA Rules"
L18: O2 = "KSA status (Mandatory / Optional / Conditional / Not applicable) in the XML format"
L19: U2 = "KSA specific format"
L20: E3 = "Group ID"
L21: F3 = "Term ID"
L22: H3 = "Invoice (/ubl:Invoice/) tag"
L23: I3 = "Cardinality"
L24: J3 = "Data type"
L25: O3 = "Tax invoice"
L26: P3 = "Debit note\n(tax invoice)"
L27: Q3 = "Credit note\n(tax invoice)"
L28: R3 = "Simplified invoice"
L29: S3 = "Debit note\n(simplified tax invoice)"
L30: T3 = "Credit note\n(simplified tax invoice)"
L31: Y3 = "Number of characters (minimum limit) - Standard documents "
L32: Z3 = "Number of characters (minimum limit) - Simplified documents"
L33: AA3 = "Number of characters (maximum limit) "
L34: A4 = "Business process type"
L35: B4 = "Identifies a user-defined profile of the customization of UBL being used."
L36: C4 = "NA"
L37: D4 = "Process control"
L38: E4 = "BG-2"
L39: F4 = "BT-23"
L40: H4 = "cbc:ProfileID"
L41: I4 = "0..1"
L42: J4 = "Text"
L43: M4 = "BR-KSA-EN16931-01"
L44: O4 = "M"
L45: P4 = "M"
L46: Q4 = "M"
L47: R4 = "M"
L48: S4 = "M"
L49: T4 = "M"
L50: V4 = "Not Required"
L51: W4 = "Not Required"
L52: Y4 = "-"
L53: Z4 = "-"
L54: AA4 = "-"
L55: AB4 = "Default value\nreporting:1.0"
L56: A5 = "Invoice number"
L57: B5 = "A unique identification of the Invoice."
L58: C5 = "2.1 Invoice Reference Number (IRN)"
L59: D5 = "Invoice identifier"
L60: E5 = " -"
L61: F5 = "BT-1"
L62: H5 = "cbc:ID"
L63: I5 = "1..1"
L64: J5 = "Identifier"
L65: L5 = "BR-02"
L66: M5 = "BR-KSA-F-06"
L67: O5 = "M"
L68: P5 = "M"
L69: Q5 = "M"
L70: R5 = "M"
L71: S5 = "M"
L72: T5 = "M"
L73: V5 = "Required"
L74: W5 = "Required"
L75: Y5 = "1 character "
L76: Z5 = "1 character "
L77: AA5 = "127 characters "
L78: AB5 = "2021/02/12/1230"
L79: A6 = "Unique invoice identifier"
L80: B6 = "Globally unique reference identifying the invoice."
L81: C6 = "2.2 Universally Unique Invoice Identifier in UUID format. "
L82: D6 = "Invoice UUID"
L83: E6 = " -"
L84: F6 = "KSA-1"
L85: H6 = "cbc:UUID"
L86: I6 = "1..1"
L87: J6 = "Identifier"
L88: M6 = "BR-KSA-03"
L89: O6 = "M"
L90: P6 = "M"
L91: Q6 = "M"
L92: R6 = "M"
L93: S6 = "M"
L94: T6 = "M"
L95: U6 = "letters, digits and dashes"
L96: V6 = "Not Required"
L97: W6 = "Not Required"
L98: Y6 = "-"
L99: Z6 = "-"
L100: AA6 = "-"
L101: AB6 = "3cf5ee18-ee25-44ea-a444-2c37ba7f28be"
L102: A7 = "Invoice issue date (gregorian calendar)"
L103: B7 = "The date when the Invoice was issued  as per Article 53 of the VAT Implementing Regulation"
L104: C7 = "3.1 Invoice issue date as per Article 53(5)(a) of the VAT Implementing Regulation  OR\n\n3.1 Note issue date as per Article 54(3) of the VAT Implementing Regulation"
L105: D7 = "Dates"
L106: E7 = " -"
L107: F7 = "BT-2"
L108: H7 = "cbc:IssueDate"
L109: I7 = "1..1"
L110: J7 = "Date"
L111: L7 = "BR-03"
L112: M7 = "BR-KSA-04\nBR-KSA-F-01"
L113: O7 = "M"
L114: P7 = "M"
L115: Q7 = "M"
L116: R7 = "M"
L117: S7 = "M"
L118: T7 = "M"
L119: V7 = "Required"
L120: W7 = "Required"
L121: Y7 = "-"
L122: Z7 = "-"
L123: AA7 = "-"
L124: AB7 = "2021-02-25"
L125: A8 = "Invoice issue time"
L126: B8 = "The time when the invoice was issued."
L127: C8 = "3.2 Invoice issue time OR\n3.2 Note issue time"
L128: D8 = "Times"
L129: E8 = "-"
L130: F8 = "KSA-25"
L131: H8 = "cbc:IssueTime"
L132: I8 = "1..1"
L133: J8 = "Time"
L134: M8 = "BR-KSA-70"
L135: O8 = "M"
L136: P8 = "M"
L137: Q8 = "M"
L138: R8 = "M"
L139: S8 = "M"
L140: T8 = "M"
L141: U8 = "HH:mm:ss"
L142: V8 = "Not Required"
L143: W8 = "Not Required"
L144: Y8 = "-"
L145: Z8 = "-"
L146: AA8 = "-"
L147: AB8 = "16:55:24"
L148: A9 = "Invoice type code"
L149: B9 = "A code specifying the functional type of the Invoice."
L150: C9 = "1.1 Invoice Type Description"
L151: D9 = "Invoice type code"
L152: E9 = " -"
L153: F9 = "BT-3"
L154: H9 = "cbc:InvoiceTypeCode"
L155: I9 = "1..1"
L156: J9 = "String"
L157: L9 = "BR-04\nBR-CL-01"
L158: M9 = "BR-KSA-05\n"
L159: O9 = "M"
L160: P9 = "M"
L161: Q9 = "M"
L162: R9 = "M"
L163: S9 = "M"
L164: T9 = "M"
L165: U9 = "Subset of UN/CEFACT code list 1001, D.16B"
L166: V9 = "Not Required\n(The invoice type -not the code- will be printed in the title)"
L167: W9 = "Not Required\n(The invoice type -not the code- will be printed in the title)"
L168: Y9 = "-"
L169: Z9 = "-"
L170: AA9 = "-"
L171: AB9 = "388"
L172: A10 = "Invoice type transactions"
L173: B10 = "A code of the invoice subtype and invoices transactions."
L174: C10 = "1.1 Invoice Type Description\n1.2 Special billing agreement flags (not mutually exclusive)\n1.3 Special transaction type flags (not mutually exclusive)"
L175: D10 = "Invoice transaction code"
L176: E10 = " -"
L177: F10 = "KSA-2"
L178: H10 = "cbc:InvoiceTypeCode / @name"
L179: I10 = "0..1"
L180: J10 = "String"
L181: M10 = "BR-KSA-06\nBR-KSA-07\nBR-KSA-31"
L182: O10 = "M"
L183: P10 = "M"
L184: Q10 = "M"
L185: R10 = "M"
L186: S10 = "M"
L187: T10 = "M"
L188: U10 = "Structure:\nNNPNESB\nwhere\nNN (positions 1 and 2) = invoice subtype:\n- 01 for tax invoice\n- 02 for simplified tax invoice\nP (position 3) = 3rd Party invoice transaction,
L189: 0 for false, 1 for true\nN (position 4) = Nominal invoice transaction, 0 for false, 1 for true\nE (position 5) = Exports invoice transaction, 0 for false, 1 for true\nS (position
L190: 6) = Summary invoice transaction, 0 for false, 1 for true\nB (position 7) = Self-billed invoice transaction, ) for false, 1 for true"
L191: V10 = "Not Required - (For Self-billed invoices, it should be marked as \"Self-billed Tax Invoice\" on human readable form in the title)\"\n"
L192: W10 = "Not Required"
L193: Y10 = "-"
L194: Z10 = "-"
L195: AA10 = "-"
L196: AB10 = "010100"
L197: A11 = "Invoice note"
L198: B11 = "A textual note that gives unstructured information that is relevant to the Invoice as a whole."
L199: C11 = "10.1 Notes, to enter any information not captured in invoice fields"
L200: D11 = "Notes"
L201: E11 = " BG-1"
L202: F11 = "BT-22"
L203: H11 = "cbc:Note"
L204: I11 = "0..*"
L205: J11 = "Text"
L206: M11 = "BR-KSA-F-06"
L207: O11 = "O"
L208: P11 = "O"
L209: Q11 = "O"
L210: R11 = "O"
L211: S11 = "O"
L212: T11 = "O"
L213: V11 = "Not Required"
L214: W11 = "Not Required"
L215: Y11 = "0 characters"
L216: Z11 = "0 characters"
L217: AA11 = "1,000 characters"
L218: AB11 = "Unstructured text"
L219: A12 = "Invoice currency code"
L220: B12 = "The currency in which all Invoice amounts are given, except for the Total VAT amount in accounting currency."
L221: C12 = "NA"
L222: D12 = "Currencies"
L223: E12 = " -"
L224: F12 = "BT-5"
L225: H12 = "cbc:DocumentCurrencyCode"
L226: I12 = "0..1"
L227: J12 = "Code"
L228: L12 = "BR-05\nBR-CL-04"
L229: M12 = "BR-KSA-CL-02"
L230: O12 = "M"
L231: P12 = "M"
L232: Q12 = "M"
L233: R12 = "M"
L234: S12 = "M"
L235: T12 = "M"
L236: V12 = "Not Required"
L237: W12 = "Not Required"
L238: Y12 = "-"
L239: Z12 = "-"
L240: AA12 = "-"
L241: AB12 = "SAR"
L242: A13 = "Tax currency code"
L243: B13 = "The currency used for VAT accounting and reporting purposes as accepted or required in the country of the Seller.\n\nShall be used in combination with the Total VAT amount
L244: in accounting currency (BT-111)."
L245: C13 = "NA"
L246: D13 = "Currencies"
L247: E13 = " -"
L248: F13 = "BT-6"
L249: H13 = "cbc:TaxCurrencyCode"
L250: I13 = "0..1"
L251: J13 = "Code"
L252: L13 = "BR-CL-05"
L253: M13 = "BR-KSA-EN16931-02\nBR-KSA-68"
L254: O13 = "M"
L255: P13 = "M"
L256: Q13 = "M"
L257: R13 = "M"
L258: S13 = "M"
L259: T13 = "M"
L260: U13 = "ISO 4217 Currency codes"
L261: V13 = "Required"
L262: W13 = "Required"
L263: Y13 = "-"
L264: Z13 = "-"
L265: AA13 = "-"
L266: AB13 = "SAR"
L267: A14 = "Purchase order ID"
L268: B14 = "An identifier of a referenced purchase order, issued by the Buyer."
L269: C14 = "6.1 Purchase order"
L270: D14 = "Reference documents"
L271: E14 = " -"
L272: F14 = "BT-13"
L273: H14 = "cac:OrderReference/cbc:ID"
L274: I14 = "1..1 if its parent context exists"
L275: J14 = "Identifier"
L276: M14 = "BR-KSA-F-06"
L277: O14 = "O"
L278: P14 = "O"
L279: Q14 = "O"
L280: R14 = "O"
L281: S14 = "O"
L282: T14 = "O"
L283: V14 = "Not Required"
L284: W14 = "Not Required"
L285: Y14 = "0 characters"
L286: Z14 = "0 characters"
L287: AA14 = "127 characters "
L288: AB14 = "161313031"
L289: A15 = "Billing reference ID"
L290: B15 = "The sequential number (Invoice number BT-1) of the original invoice(s) that the credit/debit note is related to."
L291: C15 = "13.1 A reference to the original invoice(s) that the credit/debit note is related to"
L292: D15 = "Reference documents"
L293: E15 = "BG-3"
L294: F15 = "BT-25"
L295: H15 = "cac:BillingReference / cac:InvoiceDocumentReference / cbc:ID"
L296: I15 = "1..n"
L297: J15 = "Text"
L298: L15 = "BR-55"
L299: M15 = "BR-KSA-56\nBR-KSA-F-06"
L300: O15 = "NA"
L301: P15 = "M"
L302: Q15 = "M"
L303: R15 = "NA"
L304: S15 = "M"
L305: T15 = "M"
L306: U15 = "free text"
L307: V15 = "Required"
L308: W15 = "Required"
L309: Y15 = "1 character"
L310: Z15 = "1 character"
L311: AA15 = "5,000 characters "
L312: AB15 = "156166151"
L313: A16 = "Contract ID"
L314: B16 = "The identification of a contract."
L315: C16 = "6.2 Contract Number"
L316: D16 = "Reference documents"
L317: E16 = " -"
L318: F16 = "BT-12"
L319: H16 = "cac:ContractDocumentReference / cbc:ID"
L320: I16 = "1..1 if its parent context exists"
L321: J16 = "Identifier"
L322: M16 = "BR-KSA-F-06"
L323: O16 = "O"
L324: P16 = "O"
L325: Q16 = "O"
L326: R16 = "O"
L327: S16 = "O"
L328: T16 = "O"
L329: V16 = "Not Required"
L330: W16 = "Not Required"
L331: Y16 = "0 characters"
L332: Z16 = "0 characters"
L333: AA16 = "127 characters "
L334: AB16 = "161313031"
L335: A17 = "Invoice counter value"
L336: B17 = "Invoice counter value"
L337: C17 = "2.5 Invoice tamper-resistant counter value"
L338: D17 = "Invoice counter value"
L339: E17 = " -"
L340: F17 = "KSA-16"
L341: H17 = "cac:AdditionalDocumentReferene / cbc:UUID\n\n where\n cac:AdditionalDocumentReferene / cbc:ID = ICV"
L342: I17 = "0..1"
L343: J17 = "Identifier"
L344: M17 = "BR-KSA-33\nBR-KSA-34"
L345: O17 = "M"
L346: P17 = "M"
L347: Q17 = "M"
L348: R17 = "M"
L349: S17 = "M"
L350: T17 = "M"
L351: U17 = "numeric"
L352: V17 = "Not Required"
L353: W17 = "Not Required"
L354: Y17 = "-"
L355: Z17 = "-"
L356: AA17 = "-"
L357: AB17 = "46531"
L358: A18 = "Previous invoice hash"
L359: B18 = "The base64 encoded SHA256 hash of the previous invoice. \n This hash will be computed from the business payload of the previous invoice: UBL XML of the previous invoice
L360: without tags for QR code (KSA-14) and cryptographic stamp (KSA-15).\n \n For the first invoice, the previous invoice hash is
L361: \"NWZlY2ViNjZmZmM4NmYzOGQ5NTI3ODZjNmQ2OTZjNzljMmRiYzIzOWRkNGU5MWI0NjcyOWQ3M2EyN2ZiNTdlOQ==\", the equivalent for base64 encoded SHA256 of \"0\" (zero) character.\n\n\nMore details
L362: can be found in the Security Features Implementation Standard."
L363: C18 = "2.3 Previous document (invoice / note) hash."
L364: D18 = "Previous invoice hash"
L365: E18 = " -"
L366: F18 = "KSA-13"
L367: H18 = "cac:AdditionalDocumentReference / cac:Attachment / cbc:EmbeddedDocumentBinaryObject\n \n where\n cac:AdditionalDocumentReference / cbc:ID = PIH\n
L368: cac:AdditionalDocumentReference / cac:Attachment / cbc:EmbeddedDocumentBinaryObject /@mimeCode = text/plain"
L369: I18 = "0..1"
L370: J18 = "Text"
L371: M18 = "BR-KSA-26\nBR-KSA-61"
L372: O18 = "M"
L373: P18 = "M"
L374: Q18 = "M"
L375: R18 = "M"
L376: S18 = "M"
L377: T18 = "M"
L378: V18 = "Not Required"
L379: W18 = "Not Required"
L380: Y18 = "-"
L381: Z18 = "-"
L382: AA18 = "-"
L383: AB18 = "NWZlY2ViNjZmZmM4NmYzOGQ5NTI3ODZjNmQ2OTZjNzljMmRiYzIzOWRkNGU5MWI0NjcyOWQ3M2EyN2ZiNTdlOQ=="
L384: A19 = "Invoice QR code"
L385: B19 = "QR code must contain:\n- Seller VAT number\n- Seller Name\n- VAT Total\n- Invoice Total (including VAT)\n- Hash of the XML invoice\n- Invoice issue date and time\n- QR Code
L386: stamp (For simplified tax invoices and associated notes, it will be applied by the seller's device. For the tax invoice and associated notes, it will be applied by ZATCA)\n\nMore
L387: details can be found in the Security Features Implementation Standard."
L388: C19 = "2.4 QR Code"
L389: D19 = "QR code"
L390: E19 = " -"
L391: F19 = "KSA-14"
L392: H19 = "cac:AdditionalDocumentReference / cac:Attachment / cbc:EmbeddedDocumentBinaryObject\n \n where\n cac:AdditionalDocumentReference / cbc:ID = QR\n
L393: cac:AdditionalDocumentReference / cac:Attachment / cbc:EmbeddedDocumentBinaryObject /@mimeCode = text/plain"
L394: I19 = "0..1"
L395: J19 = "Text"
L396: M19 = "BR-KSA-27"
L397: O19 = "M"
L398: P19 = "M"
L399: Q19 = "M"
L400: R19 = "M"
L401: S19 = "M"
L402: T19 = "M"
L403: V19 = "Required"
L404: W19 = "Required"
L405: Y19 = "-"
L406: Z19 = "-"
L407: AA19 = "-"
L408: AB19 =
L409: "AQkxMjM0NTY3ODkCCjEyLzEyLzIwMjADBDEwMDADAzE1MPaIn2Z2jg6VqWvWV6IrZZNzLF7xvZrWXW5xRV5yFY2xFu0ycXOiyqV0k7Wsh6b1IcE2Tfzap1AQAQVsktmsv1FFQ1MxIAAAAGKblFMh9nFRSn8tvftXqo9zRSz2VEAPITSZ3W7UDHKhUx+7yXGijLtJSZGXMOc+jpKwARzDl68GmmRd75NWdOs="
L410: A20 = "Cryptographic stamp"
L411: B20 = "Invoice cryptographic stamp\n\nMore details can be found in the Security Features Implementation Standard."
L412: C20 = "12. Cryptographic Stamp"
L413: D20 = "Cryptographic stamp"
L414: E20 = " -"
L415: F20 = " KSA-15"
L416: H20 = "In the UBL extension\next:UBLExtensions / ext:UBLExtension / ext:ExtensionContent / sig:UBLDocumentSignatures xmlns:sig=
L417: \"urn:oasis:names:specification:ubl:schema:xsd:CommonSignatureComponents-2\" xmlns:sac=\"urn:oasis:names:specification:ubl:schema:xsd:SignatureAggregateComponents-2\"\nxmlns:sbc=
L418: \"urn:oasis:names:specification:ubl:schema:xsd:SignatureBasicComponents-2\"\nxmlns:xades=\"urn:oasis:names:specification:ubl:schema:xsd:XAdESv141-2\"  / sac:SignatureInformation /
L419: \n           cbc:ID = urn:oasis:names:specification:ubl:signature:1 (default value)\n           sbc:ReferencedSignatureID = urn:oasis:names:specification:ubl:signature:Invoice
L420: (default value)\n           ds:Signature - here is XMLDsig + XAdES XML generated by the EU XAdES tool for the cryptographic stamp\n\n\nIn the main UBL\ncac:Signature / cbc:ID =
L421: urn:oasis:names:specification:ubl:signature:Invoice (default value)\n\ncac:Signature / cbc:SignatureMethod = urn:oasis:names:specification:ubl:dsig:enveloped:xades (default
L422: value)\n"
L423: I20 = "0..1"
L424: J20 = "Complex tag"
L425: M20 = "Digital Identity Standards\nBR-KSA-28\nBR-KSA-29\nBR-KSA-30\nBR-KSA-60"
L426: O20 = "M"
L427: P20 = "M"
L428: Q20 = "M"
L429: R20 = "M"
L430: S20 = "M"
L431: T20 = "M"
L432: V20 = "Not Required"
L433: W20 = "Not Required"
L434: Y20 = "-"
L435: Z20 = "-"
L436: AA20 = "-"
L437: AB20 = "In the UBL extension\n<ext:UBLExtensions>\n        <ext:UBLExtension>\n
L438: <ext:ExtensionURI>urn:oasis:names:specification:ubl:dsig:enveloped:xades</ext:ExtensionURI>\n            <ext:ExtensionContent>\n                <sig:UBLDocumentSignatures
L439: xmlns:sac=\"urn:oasis:names:specification:ubl:schema:xsd:SignatureAggregateComponents-2\" xmlns:sbc=\"urn:oasis:names:specification:ubl:schema:xsd:SignatureBasicComponents-2\"
L440: xmlns:sig=\"urn:oasis:names:specification:ubl:schema:xsd:CommonSignatureComponents-2\">\n                    <sac:SignatureInformation>\n
L441: <cbc:ID>urn:oasis:names:specification:ubl:signature:1</cbc:ID>\n
L442: <sbc:ReferencedSignatureID>urn:oasis:names:specification:ubl:signature:Invoice</sbc:ReferencedSignatureID>\n                        <ds:Signature Id=\"signature\"
L443: xmlns:ds=\"http://www.w3.org/2000/09/xmldsig#\">\n                            <ds:SignedInfo>\n                                <ds:CanonicalizationMethod
L444: Algorithm=\"http://www.w3.org/2006/12/xml-c14n11\"/>\n                                <ds:SignatureMethod Algorithm=\"http://www.w3.org/2001/04/xmldsig-more#ecdsa-sha256\"/>\n
L445: <ds:Reference Id=\"invoiceSignedData\" URI=\"\">\n                                    <ds:Transforms>\n                                        <ds:Transform
L446: Algorithm=\"http://www.w3.org/TR/1999/REC-xpath-19991116\">\n                                            <ds:XPath>not(//ancestor-or-self::ext:UBLExtensions)</ds:XPath>\n
L447: </ds:Transform>\n                                        <ds:Transform Algorithm=\"http://www.w3.org/TR/1999/REC-xpath-19991116\">\n
L448: <ds:XPath>not(//ancestor-or-self::cac:Signature)</ds:XPath>\n                                        </ds:Transform>\n                                        <ds:Transform
L449: Algorithm=\"http://www.w3.org/TR/1999/REC-xpath-19991116\">\n
L450: <ds:XPath>not(//ancestor-or-self::cac:AdditionalDocumentReference[cbc:ID='QR'])</ds:XPath>\n                                        </ds:Transform>\n
L451: <ds:Transform Algorithm=\"http://www.w3.org/2006/12/xml-c14n11\"/>\n                                    </ds:Transforms>\n                                    <ds:DigestMethod
L452: Algorithm=\"http://www.w3.org/2001/04/xmlenc#sha256\"/>\n                                    <ds:DigestValue>tIgyb6RmuRm+rvj8tL5cbwK5eRk=</ds:DigestValue>\n
L453: </ds:Reference>\n                                <ds:Reference Type=\"http://www.w3.org/2000/09/xmldsig#SignatureProperties\" URI=\"#xadesSignedProperties\">\n
L454: <ds:DigestMethod Algorithm=\"http://www.w3.org/2001/04/xmlenc#sha256\"/>\n                                    <ds:DigestValue>skZ+8g6hyUFzbbTZvJZRyAREMiM=</ds:DigestValue>\n
L455: </ds:Reference>\n                            </ds:SignedInfo>\n
L456: <ds:SignatureValue>J3dQSz3nEQd8wagH2CBlip1fj03NTccYAQTGiU/4IhBYzylKxjB09OMBb5vXj2Lv7eXhciRoMmvSF+A9eIUd2a4b5aEm7VBkxIbyGgltNHR8u3oZ7Ee+HNWRAQU+IFCKpZoVA68Bo/g4Gy3pqNQoC7AOghUUXTjvFEBcHVgpt/5wDC8U3PwNfx9hzpU00t/b042GyLECGjPDzr8mGbI09mobT7sSb9oPPzxsC71dph+oU0ug+TAh2NheVih+HWCe870hFJvH3mZ9YcC/lcMXb80Ot+LSjgV8gcTSDz/BaOYLjEGvZrOxmoK2doUZNPi811tbq6nC4jjlrU+NRr5kQA==</ds:SignatureValue>\n
L457: <ds:KeyInfo>\n                                <ds:X509Data>\n
L458: <ds:X509Certificate>MIIDaDCCAlCgAwIBAgIKlswlvJ8beIpd9jANBgkqhkiG9w0BAQsFADBiMRkwFwYDVQQDExBNb2hkIEtoYWxpZmEgUDEyMRAwDgYDVQQKEwd0ZXMgcHdjMQkwBwYDVQQLEwAxGzAZBgkqhkiG9w0BCQEWDFRlc3RAcHdjLmNvbTELMAkGA1UEBhMCQUUwHhcNMjEwMjI1MTI1NjU3WhcNMjYwMjI1MTI1NjU3WjBiMRkwFwYDVQQDExBNb2hkIEtoYWxpZmEgUDEyMRAwDgYDVQQKEwd0ZXMgcHdjMQkwBwYDVQQLEwAxGzAZBgkqhkiG9w0BCQEWDFRlc3RAcHdjLmNvbTELMAkGA1UEBhMCQUUwggEiMA0GCSqGSIb3DQEBAQUAA4IBDwAwggEKAoIBAQDWaRBaLHqhlZDDAf+YH2H2xgtHT9tMcg3vmGuP4YT2aeG77RWnIu0bqtNiNrOK+ph7UE+B2ClyW+CRixDx82Qkn9IUX+nw28QO7ux9UBDt3nIeL6euAUPMxrnyESALXXRjTLrJK3p6vsFr3hNbP4V0t/ZDAtk36PAn6WfKZICMI63GnzWLAQz6QOGvVmOYNym93Q84W9Ttn844yfun1EVj/+XC3bYmysTPbAgPZ/vT1UgeolOrvnsEKeDR8w43C1Juuw9CVi3duekYf1WVjfuNNClocjZ0N4D7dYdg536bqtc4F8C6sBmk/2YfG/Fsqb6DSU0FU1dSj+rjZvaR6tIDAgMBAAGjIDAeMA8GCSqGSIb3LwEBCgQCBQAwCwYDVR0PBAQDAgeAMA0GCSqGSIb3DQEBCwUAA4IBAQDACtfjpOtcy5dPp1tS31rB9lJ7aeQ6dayxJGyXGovhjYZ8N60sAR/0Yfe1EkjbFLV25AGw/06jZV7Fy8jK2jR7TJnv2QnxZz4ldg2k8DolC6J4YZqI5R0THFnd09MNHcgV6ChGJNzivRRkTrwFM0qWErTCh/5wA/GHgqRKjWUA/S2P7UbKbjIA5Ba6N3K/zT4DfspxvvCp50jigPyh1e/UilQdexNFUmkUyZBisKEhpdHURHCJY2ip0iH8wZtG4oiGtisLEHJT+ZREWIzjTUKlw9ImXu2e4ptzrPBPLMGdWdQ153YCkXFKLbV97JBUzilUhJ7GouDYKj3PnUzLMCSd</ds:X509Certificate>\n
L459: </ds:X509Data>\n                            </ds:KeyInfo>\n                            <ds:Object>\n                                <xades:QualifyingProperties Target=\"signature\"
L460: xmlns:xades=\"http://uri.etsi.org/01903/v1.3.2#\">\n                                    <xades:SignedProperties Id=\"xadesSignedProperties\">\n
L461: <xades:SignedSignatureProperties>\n                                            <xades:SigningTime>2021-02-25T12:57:51Z</xades:SigningTime>\n
L462: <xades:SigningCertificate>\n                                                <xades:Cert>\n                                                    <xades:CertDigest>\n
L463: <ds:DigestMethod Algorithm=\"http://www.w3.org/2001/04/xmlenc#sha256\"/>\n
L464: <ds:DigestValue>p6/1GNOqntK37JwfUub56vSecg0=</ds:DigestValue>\n                                                    </xades:CertDigest>\n
L465: <xades:IssuerSerial>\n                                                        <ds:X509IssuerName>C=SA,  E=Test@test Taxpayer.com, OU=&quot;&quot;, O=test Taxpayer,
L466: CN=EGS0001</ds:X509IssuerName>\n                                                        <ds:X509SerialNumber>1234</ds:X509SerialNumber>\n
L467: </xades:IssuerSerial>\n                                                </xades:Cert>\n                                            </xades:SigningCertificate>\n
L468: </xades:SignedSignatureProperties>\n                                    </xades:SignedProperties>\n                                </xades:QualifyingProperties>\n
L469: </ds:Object>\n                        </ds:Signature>\n                    </sac:SignatureInformation>\n                </sig:UBLDocumentSignatures>\n
L470: </ext:ExtensionContent>\n        </ext:UBLExtension>\n    </ext:UBLExtensions>\n\n\nIn the main UBL\n<cac:Signature>\n
L471: <cbc:ID>urn:oasis:names:specification:ubl:signature:Invoice</cbc:ID>\n        <cbc:SignatureMethod>urn:oasis:names:specification:ubl:dsig:enveloped:xades</cbc:SignatureMethod>\n
L472: </cac:Signature>\n\n\n"
L473: A21 = "Other seller ID "
L474: B21 = "Other seller ID is one of the list:\n- Commercial registration number with \"CRN\" as schemeID\n- MOMRAH license with \"MOM\" as schemeID\n- MHRSD license with \"MLS\" as
L475: schemeID\n- 700 Number with \"700\" as schemeID\n- MISA license with \"SAG\" as schemeID\n- Other OD with \"OTH\" as schemeID\nIn case multiple IDs exist then one of the above must
L476: be entered following the sequence specified above "
L477: C21 = "4.4 Additional seller IDs.  "
L478: D21 = "Seller identification"
L479: E21 = "BG-5"
L480: F21 = "BT-29\nBT-29-1"
L481: H21 = "cac:AccountingSupplierParty / cac:Party / cac:PartyIdentification / cbc:ID\n\nwhere attribute schemeID is according to the description"
L482: I21 = "0..*"
L483: J21 = "Identifier"
L484: M21 = "BR-KSA-08"
L485: O21 = "M"
L486: P21 = "M"
L487: Q21 = "M"
L488: R21 = "M"
L489: S21 = "M"
L490: T21 = "M"
L491: U21 = "alphanumeric"
L492: V21 = "Required"
L493: W21 = "Not Required"
L494: Y21 = "-"
L495: Z21 = "-"
L496: AA21 = "-"
L497: AB21 = "456789123"
L498: A22 = "Address - Street"
L499: B22 = "Seller address line 1 - the main address line in an address"
L500: C22 = "4.2 Address  as per Article 53(5)(e) of the VAT Implementing Regulation."
L501: D22 = "Seller address"
L502: E22 = "BG-5"
L503: F22 = "BT-35"
L504: H22 = "cac:AccountingSupplierParty / cac:Party / cac:PostalAddress / cbc:StreetName"
L505: I22 = "0..1"
L506: J22 = "Text"
L507: L22 = "BR-08"
L508: M22 = "BR-KSA-09\nBR-KSA-F-06"
L509: O22 = "M"
L510: P22 = "M"
L511: Q22 = "M"
L512: R22 = "M"
L513: S22 = "M"
L514: T22 = "M"
L515: V22 = "Required"
L516: W22 = "Required"
L517: Y22 = "1 character"
L518: Z22 = "1 character"
L519: AA22 = "1,000 characters"
L520: AB22 = "Main street 1"
L521: A23 = "Address - Additional street"
L522: B23 = "Seller address line 2 - an additional address line in an address that can be used to give further details supplementing the main line."
L523: C23 = "4.2 Address  as per Article 53(5)(e) of the VAT Implementing Regulation."
L524: D23 = "Seller address"
L525: E23 = "BG-5"
L526: F23 = "BT-36"
L527: H23 = "cac:AccountingSupplierParty / cac:Party / cac:PostalAddress / cbc:AdditionalStreetName"
L528: I23 = "0..1"
L529: J23 = "Text"
L530: L23 = "BR-08"
L531: M23 = "BR-KSA-F-06"
L532: O23 = "O"
L533: P23 = "O"
L534: Q23 = "O"
L535: R23 = "O"
L536: S23 = "O"
L537: T23 = "O"
L538: V23 = "Required, if populated"
L539: W23 = "Required, if populated"
L540: Y23 = "0 characters"
L541: Z23 = "0 characters"
L542: AA23 = "127 characters"
L543: A24 = "Additional - Building number"
L544: B24 = "Seller address building number"
L545: C24 = "4.2 Address  as per Article 53(5)(e) of the VAT Implementing Regulation."
L546: D24 = "Seller address"
L547: E24 = "BG-5"
L548: F24 = "KSA-17"
L549: H24 = "cac:AccountingSupplierParty / cac:Party / cac:PostalAddress / cbc:BuildingNumber"
L550: I24 = "0..1"
L551: J24 = "Text"
L552: L24 = "BR-08"
L553: M24 = "BR-KSA-09\nBR-KSA-37"
L554: O24 = "M"
L555: P24 = "M"
L556: Q24 = "M"
L557: R24 = "M"
L558: S24 = "M"
L559: T24 = "M"
L560: V24 = "Required"
L561: W24 = "Required"
L562: Y24 = "-"
L563: Z24 = "-"
L564: AA24 = "-"
L565: A25 = "Address - Additional number"
L566: B25 = "Seller address additional number"
L567: C25 = "4.2 Address  as per Article 53(5)(e) of the VAT Implementing Regulation."
L568: D25 = "Seller address"
L569: E25 = "BG-5"
L570: F25 = "KSA-23"
L571: H25 = "cac:AccountingSupplierParty / cac:Party / cac:PostalAddress / cbc:PlotIdentification"
L572: I25 = "0..1"
L573: J25 = "Text"
L574: L25 = "BR-08"
L575: O25 = "O"
L576: P25 = "O"
L577: Q25 = "O"
L578: R25 = "O"
L579: S25 = "O"
L580: T25 = "O"
L581: V25 = "Required, if populated"
L582: W25 = "Required, if populated"
L583: Y25 = "-"
L584: Z25 = "-"
L585: AA25 = "-"
L586: A26 = "Address - City"
L587: B26 = "The common name of the city, town or village, where the Seller's address is located."
L588: C26 = "4.2 Address  as per Article 53(5)(e) of the VAT Implementing Regulation."
L589: D26 = "Seller address"
L590: E26 = "BG-5"
L591: F26 = "BT-37"
L592: H26 = "cac:AccountingSupplierParty / cac:Party / cac:PostalAddress / cbc:CityName"
L593: I26 = "0..1"
L594: J26 = "Text"
L595: L26 = "BR-08"
L596: M26 = "BR-KSA-09\nBR-KSA-F-06"
L597: O26 = "M"
L598: P26 = "M"
L599: Q26 = "M"
L600: R26 = "M"
L601: S26 = "M"
L602: T26 = "M"
L603: V26 = "Required"
L604: W26 = "Required"
L605: Y26 = "1 character"
L606: Z26 = "1 character"
L607: AA26 = "127 characters"
L608: AB26 = "Riyadh"
L609: A27 = "Address - Seller postal code"
L610: B27 = "Seller post code"
L611: C27 = "4.2 Address  as per Article 53(5)(e) of the VAT Implementing Regulation."
L612: D27 = "Seller address"
L613: E27 = "BG-5"
L614: F27 = "BT-38"
L615: H27 = "cac:AccountingSupplierParty / cac:Party / cac:PostalAddress / cbc:PostalZone"
L616: I27 = "0..1"
L617: J27 = "Text"
L618: L27 = "BR-08"
L619: M27 = "BR-KSA-09\nBR-KSA-66"
L620: O27 = "M"
L621: P27 = "M"
L622: Q27 = "M"
L623: R27 = "M"
L624: S27 = "M"
L625: T27 = "M"
L626: U27 = "fix 5 digits"
L627: V27 = "Required"
L628: W27 = "Required"
L629: Y27 = "-"
L630: Z27 = "-"
L631: AA27 = "-"
L632: AB27 = "72415"
L633: A28 = "Address - Province/State"
L634: B28 = "Seller country subdivision"
L635: C28 = "4.2 Address  as per Article 53(5)(e) of the VAT Implementing Regulation."
L636: D28 = "Seller address"
L637: E28 = "BG-5"
L638: F28 = "BT-39"
L639: H28 = "cac:AccountingSupplierParty / cac:Party / cac:PostalAddress / cbc:CountrySubentity"
L640: I28 = "0..1"
L641: J28 = "Text"
L642: L28 = "BR-08"
L643: M28 = "BR-KSA-F-06"
L644: O28 = "O"
L645: P28 = "O"
L646: Q28 = "O"
L647: R28 = "O"
L648: S28 = "O"
L649: T28 = "O"
L650: V28 = "Required, if populated"
L651: W28 = "Required, if populated"
L652: Y28 = "0 characters"
L653: Z28 = "0 characters"
L654: AA28 = "127 characters"
L655: AB28 = "Riyadh Region"
L656: A29 = "Address - District"
L657: B29 = "The name of the subdivision of the Seller city, town, or village in which its address is located, such as the name of its district or borough."
L658: C29 = "4.2 Address  as per Article 53(5)(e) of the VAT Implementing Regulation."
L659: D29 = "Seller address"
L660: E29 = "BG-5"
L661: F29 = "KSA-3"
L662: H29 = "cac:AccountingSupplierParty / cac:Party / cac:PostalAddress / cbc:CitySubdivisionName"
L663: I29 = "0..1"
L664: J29 = "Text"
L665: L29 = "BR-08"
L666: M29 = "BR-KSA-09\nBR-KSA-F-06"
L667: O29 = "M"
L668: P29 = "M"
L669: Q29 = "M"
L670: R29 = "M"
L671: S29 = "M"
L672: T29 = "M"
L673: V29 = "Required"
L674: W29 = "Required"
L675: Y29 = "1 character"
L676: Z29 = "1 character"
L677: AA29 = "127 characters"
L678: AB29 = "District A"
L679: A30 = "Address - Country code"
L680: B30 = "\t\nSeller country code"
L681: C30 = "4.2 Address  as per Article 53(5)(e) of the VAT Implementing Regulation."
L682: D30 = "Seller address"
L683: E30 = "BG-5"
L684: F30 = "BT-40"
L685: H30 = "cac:AccountingSupplierParty / cac:Party / cac:PostalAddress / cac:Country / cbc:IdentificationCode"
L686: I30 = "1..1 if its parent context exists"
L687: J30 = "Code"
L688: L30 = "BR-08\nBR-09\nBR-CL-14"
L689: M30 = "BR-KSA-09"
L690: O30 = "M"
L691: P30 = "M"
L692: Q30 = "M"
L693: R30 = "M"
L694: S30 = "M"
L695: T30 = "M"
L696: V30 = "Required"
L697: W30 = "Required"
L698: Y30 = "-"
L699: Z30 = "-"
L700: AA30 = "-"
L701: AB30 = "SA"
L702: A31 = "VAT number (registered) or Group VAT number"
L703: B31 = "Seller VAT identifier - taxpayer entity\nAlso known as Seller VAT identification number."
L704: C31 = "4.3 VAT registration numbers as per Article 53(5)(c) of the VAT Implementing Regulation and in case the seller is part of a VAT group then the VAT group Registration number
L705: should be entered"
L706: D31 = "Seller identification"
L707: E31 = "BG-5"
L708: F31 = "BT-31"
L709: H31 = "cac:AccountingSupplierParty / cac:Party / cac:PartyTaxScheme / cbc:CompanyID\n\nwhere  cac:AccountingSupplierParty / cac:Party / cac:PartyTaxScheme / cac:TaxScheme = VAT"
L710: I31 = "1..1 if its parent context exists"
L711: J31 = "Identifier"
L712: L31 = "\n"
L713: M31 = "BR-KSA-39\nBR-KSA-40"
L714: O31 = "M"
L715: P31 = "M"
L716: Q31 = "M"
L717: R31 = "M"
L718: S31 = "M"
L719: T31 = "M"
L720: V31 = "Required"
L721: W31 = "Required"
L722: Y31 = "-"
L723: Z31 = "-"
L724: AA31 = "-"
L725: AB31 = "3xxxxxxxxx00003  "
L726: A32 = "Seller name"
L727: B32 = "Seller name"
L728: C32 = "4.1 Name as per Article 53 of the VAT Implementing Regulation"
L729: D32 = "Seller identification"
L730: E32 = "BG-5"
L731: F32 = "BT-27"
L732: H32 = "cac:AccountingSupplierParty / cac:Party / cac:PartyLegalEntity / cbc:RegistrationName"
L733: I32 = "1..1"
L734: J32 = "Text"
L735: L32 = "BR-06"
L736: M32 = "BR-KSA-F-06"
L737: O32 = "M"
L738: P32 = "M"
L739: Q32 = "M"
L740: R32 = "M"
L741: S32 = "M"
L742: T32 = "M"
L743: V32 = "Required"
L744: W32 = "Required"
L745: Y32 = "1 character"
L746: Z32 = "1 character"
L747: AA32 = "1,000 characters"
L748: AB32 = "SELLER SA"
L749: A33 = "Other buyer ID"
L750: B33 = "Other Buyer ID, required only if buyer is not VAT registered, then one of the following must be provided:\n\n- Tax Identification Number \"TIN\" as schemeID\n- Commercial
L751: registration number with \"CRN\" as schemeID\n- MOMRAH license with \"MOM\" as schemeID\n- MHRSD license with \"MLS\" as schemeID\n- 700 Number with \"700\" as schemeID\n- MISA
L752: license with \"SAG\" as schemeID\n- National ID with \"NAT\" as schemeID\n- GCC ID with \"GCC\" as schemeID\n- Iqama Number with \"IQA\" as schemeID\n- Passport ID with \"PAS\" as
L753: schemeID\n- Other ID with \"OTH\" as schemeID\nIn case multiple IDs exist then one of the above must be entered following the sequence specified above "
L754: C33 = "5.4 Additional buyer ID"
L755: D33 = "Buyer identification"
L756: E33 = "BG-7"
L757: F33 = "BT-46\nBT-46-1"
L758: H33 = "cac:AccountingCustomerParty / cac:Party / cac:PartyIdentification / cbc:ID\n\nwhere attribute \"schemeID\" is according to the description"
L759: I33 = "0..*"
L760: J33 = "Identifier"
L761: M33 = "BR-KSA-14\nBR-KSA-49\nBR-KSA-81"
L762: O33 = "C"
L763: P33 = "C"
L764: Q33 = "C"
L765: R33 = "C"
L766: S33 = "C"
L767: T33 = "C"
L768: U33 = "alphanumeric"
L769: V33 = "Required, if populated"
L770: W33 = "Required, if populated"
L771: Y33 = "-"
L772: Z33 = "-"
L773: AA33 = "-"
L774: AB33 = "456789123"
L775: A34 = "Address - Street"
L776: B34 = "Buyer address line 1 - the main address line in an address"
L777: C34 = "5.2 Address as per Article 53(5)(e) of the VAT Implementing Regulation"
L778: D34 = "Buyer address"
L779: E34 = "BG-8"
L780: F34 = "BT-50"
L781: H34 = "cac:AccountingCustomerParty / cac:Party / cac:PostalAddress / cbc:StreetName"
L782: I34 = "0..1"
L783: J34 = "Text"
L784: L34 = "BR-10"
L785: M34 = "BR-KSA-10\nBR-KSA-63\nBR-KSA-F-06"
L786: O34 = "M"
L787: P34 = "M"
L788: Q34 = "M"
L789: R34 = "O"
L790: S34 = "O"
L791: T34 = "O"
L792: V34 = "Required"
L793: W34 = "Not Required"
L794: Y34 = "1 character"
L795: Z34 = "0 characters"
L796: AA34 = "1,000 characters"
L797: AB34 = "Main street 1"
L798: A35 = "Address - Additional street"
L799: B35 = "Buyer address line 2 - an additional address line in an address that can be used to give further details supplementing the main line."
L800: C35 = "5.2 Address as per Article 53(5)(e) of the VAT Implementing Regulation"
L801: D35 = "Buyer address"
L802: E35 = "BG-8"
L803: F35 = "BT-51"
L804: H35 = "cac:AccountingCustomerParty / cac:Party / cac:PostalAddress / cbc:AdditionalStreetName"
L805: I35 = "0..1"
L806: J35 = "Text"
L807: M35 = "BR-KSA-F-06"
L808: O35 = "O"
L809: P35 = "O"
L810: Q35 = "O"
L811: R35 = "O"
L812: S35 = "O"
L813: T35 = "O"
L814: V35 = "Required, if populated"
L815: W35 = "Not Required"
L816: Y35 = "0 characters"
L817: Z35 = "0 characters"
L818: AA35 = "127 characters"
L819: AB35 = "PO Box 14"
L820: A36 = "Address - Building number"
L821: B36 = "Buyer address building number"
L822: C36 = "5.2 Address as per Article 53(5)(e) of the VAT Implementing Regulation"
L823: D36 = "Buyer address"
L824: E36 = "BG-8"
L825: F36 = "KSA-18\n"
L826: H36 = "cac:AccountingCustomerParty / cac:Party / cac:PostalAddress / cbc:BuildingNumber"
L827: I36 = "0..1"
L828: J36 = "Text"
L829: M36 = "BR-KSA-63"
L830: O36 = "C"
L831: P36 = "C"
L832: Q36 = "C"
L833: R36 = "O"
L834: S36 = "O"
L835: T36 = "O"
L836: V36 = "Required"
L837: W36 = "Not Required"
L838: Y36 = "-"
L839: Z36 = "-"
L840: AA36 = "-"
L841: A37 = "Address - Additional number"
L842: B37 = "Buyer address additional number"
L843: C37 = "5.2 Address as per Article 53(5)(e) of the VAT Implementing Regulation"
L844: D37 = "Buyer address"
L845: E37 = "BG-8"
L846: F37 = "KSA-19"
L847: H37 = "cac:AccountingCustomerParty / cac:Party / cac:PostalAddress / cbc:PlotIdentification"
L848: I37 = "0..1"
L849: J37 = "Text"
L850: O37 = "O"
L851: P37 = "O"
L852: Q37 = "O"
L853: R37 = "O"
L854: S37 = "O"
L855: T37 = "O"
L856: V37 = "Required, if populated"
L857: W37 = "Not Required"
L858: Y37 = "-"
L859: Z37 = "-"
L860: AA37 = "-"
L861: A38 = "Address - City"
L862: B38 = "The common name of the city, town or village, where the Buyer's address is located."
L863: C38 = "5.2 Address as per Article 53(5)(e) of the VAT Implementing Regulation"
L864: D38 = "Buyer address"
L865: E38 = "BG-8"
L866: F38 = "BT-52"
L867: H38 = "cac:AccountingCustomerParty / cac:Party / cac:PostalAddress / cbc:CityName"
L868: I38 = "0..1"
L869: J38 = "Text"
L870: L38 = "BR-10"
L871: M38 = "BR-KSA-10\nBR-KSA-63\nBR-KSA-F-06"
L872: O38 = "M"
L873: P38 = "M"
L874: Q38 = "M"
L875: R38 = "O"
L876: S38 = "O"
L877: T38 = "O"
L878: V38 = "Required"
L879: W38 = "Not Required"
L880: Y38 = "1 character"
L881: Z38 = "0 characters"
L882: AA38 = "127 characters"
L883: AB38 = "Riyadh"
L884: A39 = "Address - Buyer postal code"
L885: B39 = "Buyer postal code"
L886: C39 = "5.2 Address as per Article 53(5)(e) of the VAT Implementing Regulation"
L887: D39 = "Buyer address"
L888: E39 = "BG-8"
L889: F39 = "BT-53"
L890: H39 = "cac:AccountingCustomerParty / cac:Party / cac:PostalAddress / cbc:PostalZone"
L891: I39 = "0..1"
L892: J39 = "Text"
L893: L39 = "BR-10"
L894: M39 = "BR-KSA-63\nBR-KSA-67"
L895: O39 = "C"
L896: P39 = "C"
L897: Q39 = "C"
L898: R39 = "O"
L899: S39 = "O"
L900: T39 = "O"
L901: V39 = "Required"
L902: W39 = "Not Required"
L903: Y39 = "-"
L904: Z39 = "-"
L905: AA39 = "-"
L906: A40 = "Address - Province/State"
L907: B40 = "Buyer country subdivision"
L908: C40 = "5.2 Address as per Article 53(5)(e) of the VAT Implementing Regulation"
L909: D40 = "Buyer address"
L910: E40 = "BG-8"
L911: F40 = "BT-54"
L912: H40 = "cac:AccountingCustomerParty / cac:Party / cac:PostalAddress / cbc:CountrySubentity"
L913: I40 = "0..1"
L914: J40 = "Text"
L915: M40 = "BR-KSA-F-06"
L916: O40 = "O"
L917: P40 = "O"
L918: Q40 = "O"
L919: R40 = "O"
L920: S40 = "O"
L921: T40 = "O"
L922: V40 = "Required, if populated"
L923: W40 = "Not Required"
L924: Y40 = "0 characters"
L925: Z40 = "0 characters"
L926: AA40 = "127 characters"
L927: AB40 = "Riyadh Region"
L928: A41 = "Address - District"
L929: B41 = "The name of the subdivision of the Buyer city, town, or village in which its address is located, such as the name of its district or borough."
L930: C41 = "5.2 Address as per Article 53(5)(e) of the VAT Implementing Regulation"
L931: D41 = "Buyer address"
L932: E41 = "BG-8"
L933: F41 = "KSA-4"
L934: H41 = "cac:AccountingCustomerParty / cac:Party / cac:PostalAddress / cbc:CitySubdivisionName"
L935: I41 = "0..1"
L936: J41 = "Text"
L937: M41 = "BR-KSA-63\nBR-KSA-F-06"
L938: O41 = "C"
L939: P41 = "C"
L940: Q41 = "C"
L941: R41 = "O"
L942: S41 = "O"
L943: T41 = "O"
L944: V41 = "Required"
L945: W41 = "Not Required"
L946: Y41 = "1 character "
L947: Z41 = "0 characters"
L948: AA41 = "127 characters"
L949: AB41 = "District B"
L950: A42 = "Address - Country code"
L951: B42 = "Buyer country code"
L952: C42 = "5.2 Address as per Article 53(5)(e) of the VAT Implementing Regulation"
L953: D42 = "Buyer address"
L954: E42 = "BG-8"
L955: F42 = "BT-55"
L956: H42 = "cac:AccountingCustomerParty / cac:Party / cac:PostalAddress  / cac:Country / cbc:IdentificationCode"
L957: I42 = "1..1 if its parent context exists"
L958: J42 = "Code"
L959: L42 = "BR-CL-14\nBR-10"
L960: M42 = "BR-KSA-10\nBR-KSA-63"
L961: O42 = "M"
L962: P42 = "M"
L963: Q42 = "M"
L964: R42 = "O"
L965: S42 = "O"
L966: T42 = "O"
L967: V42 = "Required"
L968: W42 = "Not Required"
L969: Y42 = "-"
L970: Z42 = "-"
L971: AA42 = "-"
L972: AB42 = "SA"
L973: A43 = "VAT number (registered) or Group VAT number"
L974: B43 = "The Buyer's VAT identifier (also known as Buyer VAT identification number)."
L975: C43 = "5.3 VAT registration number (if applicable) for the buye rand in case the buyer is part of a VAT group then the VAT group Registration number should be entered"
L976: D43 = "Buyer identification"
L977: E43 = "BG-7"
L978: F43 = "BT-48"
L979: H43 = "cac:AccountingCustomerParty / cac:Party / cac:PartyTaxScheme / cbc:CompanyID\n\nwhere  cac:AccountingCustomerParty / cac:Party / cac:PartyTaxScheme / cac:TaxScheme = VAT"
L980: I43 = "1..1 if its parent context exists"
L981: J43 = "Identifier"
L982: M43 = "BR-KSA-44\nBR-KSA-46"
L983: O43 = "C"
L984: P43 = "C"
L985: Q43 = "C"
L986: R43 = "O"
L987: S43 = "O"
L988: T43 = "O"
L989: V43 = "Required"
L990: W43 = "Not Required"
L991: Y43 = "-"
L992: Z43 = "-"
L993: AA43 = "-"
L994: AB43 = "3xxxxxxxxx00003"
L995: A44 = "Buyer name"
L996: B44 = "The full name of the Buyer."
L997: C44 = "5.1 Name, as per Article 53 of the VAT Implementing Regulation"
L998: D44 = "Buyer identification"
L999: E44 = "BG-7"
L1000: F44 = "BT-44"
L1001: H44 = "cac:AccountingCustomerParty / cac:Party /  cac:PartyLegalEntity / cbc:RegistrationName"
L1002: I44 = "1..1 if its parent context exists"
L1003: J44 = "Text"
L1004: M44 = "BR-KSA-25\nBR-KSA-42\nBR-KSA-71\nBR-KSA-F-06"
L1005: O44 = "M"
L1006: P44 = "M"
L1007: Q44 = "M"
L1008: R44 = "C"
L1009: S44 = "C"
L1010: T44 = "C"
L1011: V44 = "Required"
L1012: W44 = "Required, if populated"
L1013: Y44 = "1 character"
L1014: Z44 = "0 characters"
L1015: AA44 = "1,000 characters"
L1016: AB44 = "BUYER SA"
L1017: A45 = "Supply date (gregorian calendar)"
L1018: B45 = "The date when the supply is performed\nFor credit and debit notes , it acts as the original supply date. "
L1019: C45 = "3.3 Supply Date"
L1020: D45 = "Delivery dates"
L1021: E45 = "BG-13"
L1022: F45 = "KSA-5"
L1023: H45 = "cac:Delivery / cbc:ActualDeliveryDate"
L1024: I45 = "0..1"
L1025: J45 = "Date"
L1026: M45 = "BR-KSA-15\nBR-KSA-F-01\nBR-KSA-72"
L1027: O45 = "C"
L1028: P45 = "C"
L1029: Q45 = "C"
L1030: R45 = "C"
L1031: S45 = "C"
L1032: T45 = "C"
L1033: V45 = "Required"
L1034: W45 = "Required"
L1035: Y45 = "-"
L1036: Z45 = "-"
L1037: AA45 = "-"
L1038: AB45 = "2021-02-26"
L1039: A46 = "Supply end date"
L1040: B46 = "Calendar field \"End Date\" for Continuous Supplies."
L1041: C46 = "3.3 Supply Date"
L1042: D46 = "Delivery dates"
L1043: E46 = " -"
L1044: F46 = "KSA-24"
L1045: H46 = "cac:Delivery / cbc:LatestDeliveryDate"
L1046: I46 = "0..1"
L1047: J46 = "Date"
L1048: M46 = "BR-KSA-F-01\nBR-KSA-35\nBR-KSA-36\nBR-KSA-72"
L1049: O46 = "C"
L1050: P46 = "C"
L1051: Q46 = "C"
L1052: R46 = "C"
L1053: S46 = "C"
L1054: T46 = "C"
L1055: V46 = "Required"
L1056: W46 = "Required"
L1057: Y46 = "-"
L1058: Z46 = "-"
L1059: AA46 = "-"
L1060: AB46 = "2021-02-26"
L1061: A47 = "Payment means type code"
L1062: B47 = "The means, expressed as code, for how a payment is expected to be or has been settled.\nEntries from the UNTDID 4461 code list "
L1063: C47 = "9.1 Payment means, to specify if mode of payment is cash, credit/debit cards, bank transfer, credit, and/or others."
L1064: D47 = "Payment instructions - Payment mean"
L1065: E47 = "BG-16"
L1066: F47 = "BT-81"
L1067: H47 = "cac:PaymentMeans / cbc:PaymentMeansCode"
L1068: I47 = "1..n"
L1069: J47 = "Code"
L1070: L47 = "BR-49\nBR-CL-16"
L1071: M47 = "BR-KSA-16"
L1072: O47 = "O"
L1073: P47 = "O"
L1074: Q47 = "O"
L1075: R47 = "O"
L1076: S47 = "O"
L1077: T47 = "O"
L1078: U47 = "subset of UNTDID 4461"
L1079: V47 = "Not Required"
L1080: W47 = "Not Required"
L1081: Y47 = "-"
L1082: Z47 = "-"
L1083: AA47 = "-"
L1084: AB47 = "30"
L1085: A48 = "Reasons for issuance of credit / debit note"
L1086: B48 = "Reasons for issuance of credit / debit note as per Article 40 (paragraph 1) and Article 54 (3) of KSA VAT regulations, a Credit and Debit Note is issued for these 5
L1087: instances:\n- Cancellation or suspension of the supplies after its occurrence either wholly or partially (تم إلغاء أو وقف التوريد بعد حدوثه أو اعتباره كلياً أو جزئياً)\n- In case
L1088: of essential change or amendment in the supply, which leads to the change of the VAT due (وجود تغيير أو تعديل جوهري في طبيعة التوريد بحيث يؤدي الى تغيير الضريبة المستحقة)\n-
L1089: Amendment of the supply value which is pre-agreed upon between the supplier and consumer (تم الاتفاق على تعديل قيمة التوريد مسبقاً)\n- In case of goods or services refund. (عند
L1090: ترجيع السلع أو الخدمات)\n- In case of change in Seller's or Buyer's information (عند التعديل على بيانات المورد أو المشتري)"
L1091: C48 = "13.2 Reason for issuance of credit / debit note as per the VAT Implementing Regulation"
L1092: D48 = "Payment instructions - credit / debit note reason"
L1093: E48 = " -"
L1094: F48 = "KSA-10"
L1095: H48 = "cac:PaymentMeans / cbc:InstructionNote"
L1096: I48 = "0..*"
L1097: J48 = "Text"
L1098: M48 = "BR-KSA-17\nBR-KSA-F-06"
L1099: O48 = "NA"
L1100: P48 = "M"
L1101: Q48 = "M"
L1102: R48 = "NA"
L1103: S48 = "M"
L1104: T48 = "M"
L1105: U48 = "string"
L1106: V48 = "Required"
L1107: W48 = "Required"
L1108: Y48 = "1 character"
L1109: Z48 = "1 character"
L1110: AA48 = "1,000 characters"
L1111: AB48 = "Cancellation or suspension of the supplies after its occurrence either wholly or partially"
L1112: A49 = "Payment terms"
L1113: B49 = "The payment terms, if mode of payment is credit. Free text"
L1114: C49 = "9.2 Payment Terms, if mode of payment is by credit."
L1115: D49 = "Payment instructions - Credit transfer"
L1116: E49 = "BG-17"
L1117: F49 = "KSA-22"
L1118: H49 = "cac:PaymentMeans / cac:PayeeFinancialAccount / cbc:PaymentNote"
L1119: I49 = "0..1"
L1120: J49 = "Text"
L1121: M49 = "BR-KSA-F-06"
L1122: O49 = "O"
L1123: P49 = "O"
L1124: Q49 = "O"
L1125: R49 = "O"
L1126: S49 = "O"
L1127: T49 = "O"
L1128: V49 = "Not Required"
L1129: W49 = "Not Required"
L1130: Y49 = "0 characters"
L1131: Z49 = "0 characters"
L1132: AA49 = "1,000 characters"
L1133: AB49 = "Payment by credit"
L1134: A50 = "Payment account identifier"
L1135: B50 = "The account number, IBAN, to which the transfer should be made.\nIn the case of factoring this account is owned by the factor."
L1136: C50 = "9.3 Supplier’s Bank Account details, if mode of payment is by credit."
L1137: D50 = "Payment instructions - Credit transfer"
L1138: E50 = "BG-17"
L1139: F50 = "BT-84"
L1140: H50 = "cac:PaymentMeans / cac:PayeeFinancialAccount / cbc:ID"
L1141: I50 = "0..1"
L1142: J50 = "Text"
L1143: L50 = "BR-61"
L1144: M50 = "BR-KSA-F-06"
L1145: O50 = "O"
L1146: P50 = "O"
L1147: Q50 = "O"
L1148: R50 = "O"
L1149: S50 = "O"
L1150: T50 = "O"
L1151: V50 = "Not Required"
L1152: W50 = "Not Required"
L1153: Y50 = "0 characters"
L1154: Z50 = "0 characters"
L1155: AA50 = "127 characters"
L1156: AB50 = "SA000000000000001"
L1157: A51 = "Document level allowance indicator"
L1158: B51 = "An indicator that this AllowanceCharge describes a discount.\nThe value of this tag indicating discount (Allowance) must be \"false\"."
L1159: C51 = "NA"
L1160: D51 = "Allowance (discount) at document level"
L1161: E51 = "BG-20"
L1162: F51 = "-"
L1163: H51 = "cac:AllowanceCharge / cbc:ChargeIndicator"
L1164: I51 = "1..1 if its parent context exists"
L1165: J51 = "boolean"
L1166: M51 = "BR-KSA-F-02"
L1167: O51 = "C"
L1168: P51 = "C"
L1169: Q51 = "C"
L1170: R51 = "C"
L1171: S51 = "C"
L1172: T51 = "C"
L1173: V51 = "Not Required"
L1174: W51 = "Not Required"
L1175: Y51 = "-"
L1176: Z51 = "-"
L1177: AA51 = "-"
L1178: AB51 = "Fixed value \"false\""
L1179: A52 = "Document level allowance percentage"
L1180: B52 = "The percentage that may be used, in conjunction with the document level allowance base amount, to calculate the document level allowance amount."
L1181: C52 = "8.1 Discount or rebate percentage, if discount is provided at invoice level"
L1182: D52 = "Allowance (discount) at document level"
L1183: E52 = "BG-20"
L1184: F52 = "BT-94"
L1185: H52 = "cac:AllowanceCharge / cbc:MultiplierFactorNumeric\n\n\nWith cbc:ChargeIndicator=\"false\""
L1186: I52 = "0..1"
L1187: J52 = "Percentage"
L1188: M52 = "BR-KSA-DEC-01\nBR-KSA-EN16931-03\nBR-KSA-EN16931-04\nBR-KSA-EN16931-05"
L1189: O52 = "C"
L1190: P52 = "C"
L1191: Q52 = "C"
L1192: R52 = "C"
L1193: S52 = "C"
L1194: T52 = "C"
L1195: U52 = "Upto 2 decimal places, in Arabic numerals (The following numerals: 1234567890)\nValue between 0.00 and 100.00"
L1196: V52 = "Not Required"
L1197: W52 = "Not Required"
L1198: Y52 = "-"
L1199: Z52 = "-"
L1200: AA52 = "-"
L1201: AB52 = "20"
L1202: A53 = "Document level allowance amount"
L1203: B53 = "The amount of an allowance, without VAT."
L1204: C53 = "8.2 Discount or rebate amount, if discount is provided at invoice level as per Article 53 of the VAT Implementing Regulation"
L1205: D53 = "Allowance (discount) at document level"
L1206: E53 = "BG-20"
L1207: F53 = "BT-92"
L1208: H53 = "cac:AllowanceCharge / cbc:Amount\n\nWith cbc:ChargeIndicator=\"false\""
L1209: I53 = "1..1 if its parent context exists"
L1210: J53 = "Amount"
L1211: L53 = "BR-31\nBR-DEC-01\n"
L1212: M53 = "BR-KSA-F-04\nBR-KSA-EN16931-03"
L1213: O53 = "C"
L1214: P53 = "C"
L1215: Q53 = "C"
L1216: R53 = "C"
L1217: S53 = "C"
L1218: T53 = "C"
L1219: U53 = "Up to 2 decimal places, Arabic numerals (EX: 123456)\nMaximum 14 characters"
L1220: V53 = "Required, if populated"
L1221: W53 = "Required, if populated"
L1222: Y53 = "-"
L1223: Z53 = "-"
L1224: AA53 = "-"
L1225: AB53 = "24"
L1226: A54 = "Currency for document level allowance amount"
L1227: B54 = "Currency for document level allowance amount"
L1228: C54 = "8.2 Discount or rebate amount, if discount is provided at invoice level as per Article 53 of the VAT Implementing Regulation"
L1229: D54 = "Allowance (discount) at document level"
L1230: E54 = "BG-20"
L1231: F54 = "BT-5"
L1232: H54 = "cac:AllowanceCharge / cbc:Amount @currencyID"
L1233: I54 = "1..1 if its parent context exists"
L1234: J54 = "Code"
L1235: L54 = "BR-CL-03"
L1236: M54 = "BR-KSA-CL-02"
L1237: O54 = "C"
L1238: P54 = "C"
L1239: Q54 = "C"
L1240: R54 = "C"
L1241: S54 = "C"
L1242: T54 = "C"
L1243: V54 = "Required, if populated"
L1244: W54 = "Required, if populated"
L1245: Y54 = "-"
L1246: Z54 = "-"
L1247: AA54 = "-"
L1248: AB54 = "SAR"
L1249: A55 = "Document level allowance base amount"
L1250: B55 = "The base amount that may be used, in conjunction with the document level allowance percentage, to calculate the document level allowance amount."
L1251: C55 = "8.1 Discount or rebate percentage, if discount is provided at invoice level"
L1252: D55 = "Allowance (discount) at document level"
L1253: E55 = "BG-20"
L1254: F55 = "BT-93"
L1255: H55 = "cac:AllowanceCharge / cbc:BaseAmount\n\n\nWith cbc:ChargeIndicator=\"false\""
L1256: I55 = "0..1 "
L1257: J55 = "Amount"
L1258: L55 = "BR-DEC-02"
L1259: M55 = "BR-KSA-F-04\nBR-KSA-EN16931-03\nBR-KSA-EN16931-04\nBR-KSA-EN16931-05"
L1260: O55 = "C"
L1261: P55 = "C"
L1262: Q55 = "C"
L1263: R55 = "C"
L1264: S55 = "C"
L1265: T55 = "C"
L1266: U55 = "Up to 2 decimal places, Arabic numerals (EX: 123456)\nMaximum 14 characters"
L1267: V55 = "Not Required"
L1268: W55 = "Not Required"
L1269: Y55 = "-"
L1270: Z55 = "-"
L1271: AA55 = "-"
L1272: AB55 = "120"
L1273: A56 = "Currency for document level allowance base amount"
L1274: B56 = "Currency for document level allowance base amount."
L1275: C56 = "8.1 Discount or rebate percentage, if discount is provided at invoice level"
L1276: D56 = "Allowance (discount) at document level"
L1277: E56 = "BG-20"
L1278: F56 = "BT-5"
L1279: H56 = "cac:AllowanceCharge / cbc:BaseAmount @currencyID\n"
L1280: I56 = "1..1 if its parent context exists"
L1281: J56 = "Code"
L1282: L56 = "BR-CL-03"
L1283: M56 = "BR-KSA-CL-02"
L1284: O56 = "C"
L1285: P56 = "C"
L1286: Q56 = "C"
L1287: R56 = "C"
L1288: S56 = "C"
L1289: T56 = "C"
L1290: V56 = "Not Required"
L1291: W56 = "Not Required"
L1292: Y56 = "-"
L1293: Z56 = "-"
L1294: AA56 = "-"
L1295: AB56 = "SAR"
L1296: A57 = "Document level allowance VAT category code"
L1297: B57 = "A coded identification of what VAT category applies to the document level allowance."
L1298: C57 = "8.1 Discount or rebate percentage, if discount is provided at invoice level  OR\n8.2 Discount or rebate amount, if discount is provided at invoice level as per Article 53 of
L1299: the VAT Implementing Regulation"
L1300: D57 = "Allowance (discount) at document level"
L1301: E57 = "BG-20"
L1302: F57 = "BT-95"
L1303: H57 = "cac:AllowanceCharge / cac:TaxCategory / cbc:ID\n\n\nWith cbc:ChargeIndicator=\"false\""
L1304: I57 = "1..1 if its parent context exists"
L1305: J57 = "Code"
L1306: L57 = "BR-32\nBR-O-13\nBR-CL-18"
L1307: M57 = "BR-KSA-18\n"
L1308: O57 = "C"
L1309: P57 = "C"
L1310: Q57 = "C"
L1311: R57 = "C"
L1312: S57 = "C"
L1313: T57 = "C"
L1314: U57 = "Subset of UNCL5305 as specified in 11.2.4 of the XML implementation standards "
L1315: V57 = "Not Required"
L1316: W57 = "Not Required"
L1317: Y57 = "-"
L1318: Z57 = "-"
L1319: AA57 = "-"
L1320: AB57 = "S"
L1321: A58 = "Document level allowance VAT rate"
L1322: B58 = "The VAT rate, represented as percentage that applies to the document level allowance."
L1323: C58 = "8.1 Discount or rebate percentage, if discount is provided at invoice level  OR\n8.2 Discount or rebate amount, if discount is provided at invoice level as per Article 53 of
L1324: the VAT Implementing Regulation"
L1325: D58 = "Allowance (discount) at document level"
L1326: E58 = "BG-20"
L1327: F58 = "BT-96"
L1328: H58 = "cac:AllowanceCharge / cac:TaxCategory / cbc:Percent\n\n\nWith cbc:ChargeIndicator=\"false\""
L1329: I58 = "1..1 if its parent context exists"
L1330: J58 = "Percentage"
L1331: L58 = "BR-S-06\nBR-Z-06\nBR-E-06"
L1332: M58 = "BR-KSA-12\nBR-KSA-DEC-02"
L1333: O58 = "C"
L1334: P58 = "C"
L1335: Q58 = "C"
L1336: R58 = "C"
L1337: S58 = "C"
L1338: T58 = "C"
L1339: U58 = "Upto 2 decimal places, in Arabic numerals (EX: 123456)\nValue between 0.00 and 100.00"
L1340: V58 = "Not Required"
L1341: W58 = "Not Required"
L1342: Y58 = "-"
L1343: Z58 = "-"
L1344: AA58 = "-"
L1345: AB58 = "20"
L1346: A59 = "Reason for the document level allowance"
L1347: B59 = "Each document-level allowance must have the reason for the document-level allowance"
L1348: C59 = "NA"
L1349: D59 = "Allowance (discount) at document level"
L1350: E59 = "BG-20"
L1351: F59 = "BT-97"
L1352: H59 = "cac:AllowanceCharge/cbc:AllowanceChargeReason\n\nWith cbc:ChargeIndicator=\"false\""
L1353: I59 = "0..1\n"
L1354: J59 = "Text"
L1355: M59 = "BR-KSA-F-06"
L1356: O59 = "O"
L1357: P59 = "O"
L1358: Q59 = "O"
L1359: R59 = "O"
L1360: S59 = "O"
L1361: T59 = "O"
L1362: V59 = "Not Required"
L1363: W59 = "Not Required"
L1364: Y59 = 0
L1365: Z59 = 0
L1366: AA59 = "1,000 characters"
L1367: AB59 = "Discount"
L1368: A60 = "Code for the reason for document level allowance"
L1369: B60 = "A reason code corresponding to the reason for the document-level allowance."
L1370: C60 = "NA"
L1371: D60 = "Allowance (discount) at document level"
L1372: E60 = "BG-20"
L1373: F60 = "BT-98"
L1374: H60 = "cac:AllowanceCharge/cbc:AllowanceChargeReasonCode\n\n\nWith cbc:ChargeIndicator=\"false\""
L1375: I60 = "0..1\n"
L1376: J60 = "Code"
L1377: O60 = "O"
L1378: P60 = "O"
L1379: Q60 = "O"
L1380: R60 = "O"
L1381: S60 = "O"
L1382: T60 = "O"
L1383: U60 = "Use UNTDID 5189 code list entries. The code which describes reason for the document-level discount, and the reason for the document-level discount must apply to the same
L1384: document-level discount reason."
L1385: V60 = "Not Required"
L1386: W60 = "Not Required"
L1387: Y60 = "-"
L1388: Z60 = "-"
L1389: AA60 = "-"
L1390: AB60 = "95"
L1391: A61 = "Tax scheme ID"
L1392: B61 = "Mandatory element. Use “VAT”"
L1393: C61 = "NA"
L1394: D61 = "Allowance (discount) at document level"
L1395: E61 = "BG-20"
L1396: F61 = "KSA-21"
L1397: H61 = "cac:AllowanceCharge / cac:TaxCategory / cac:TaxScheme / cbc:ID"
L1398: I61 = "1..1 if its parent context exists"
L1399: J61 = "string"
L1400: O61 = "C"
L1401: P61 = "C"
L1402: Q61 = "C"
L1403: R61 = "C"
L1404: S61 = "C"
L1405: T61 = "C"
L1406: V61 = "Not Required"
L1407: W61 = "Not Required"
L1408: Y61 = "-"
L1409: Z61 = "-"
L1410: AA61 = "-"
L1411: AB61 = "VAT"
L1412: A62 = "Document level charge indicator"
L1413: B62 = "An indicator that this AllowanceCharge describes a Charge.\nThe value of this tag indicating Charge must be \"true\"."
L1414: C62 = "NA"
L1415: D62 = "Charge at document level"
L1416: E62 = "BG-21"
L1417: F62 = "-"
L1418: H62 = "cac:AllowanceCharge / cbc:ChargeIndicator"
L1419: I62 = "1..1 if its parent context exists"
L1420: J62 = "boolean"
L1421: M62 = "BR-KSA-F-02"
L1422: O62 = "C"
L1423: P62 = "C"
L1424: Q62 = "C"
L1425: R62 = "C"
L1426: S62 = "C"
L1427: T62 = "C"
L1428: V62 = "Not Required"
L1429: W62 = "Not Required"
L1430: Y62 = "-"
L1431: Z62 = "-"
L1432: AA62 = "-"
L1433: AB62 = "Fixed value \"true\""
L1434: A63 = "Document level charge percentage"
L1435: B63 = "The percentage that may be used, in conjunction with the document level charge base amount to calculate the document level charge amount ."
L1436: C63 = "NA"
L1437: D63 = "Charge at document level"
L1438: E63 = "BG-21"
L1439: F63 = "BT-101"
L1440: H63 = "cac:AllowanceCharge / cbc:MultiplierFactorNumeric\n\n\nWith cbc:ChargeIndicator=\"true\""
L1441: I63 = "0..1"
L1442: J63 = "Percentage"
L1443: M63 = "BR-KSA-EN16931-03\nBR-KSA-EN16931-04\nBR-KSA-EN16931-05"
L1444: O63 = "C"
L1445: P63 = "C"
L1446: Q63 = "C"
L1447: R63 = "C"
L1448: S63 = "C"
L1449: T63 = "C"
L1450: U63 = "Up to 2 decimal places, in Arabic numerals (The following numerals: 1234567890)"
L1451: V63 = "Not Required"
L1452: W63 = "Not Required"
L1453: Y63 = "-"
L1454: Z63 = "-"
L1455: AA63 = "-"
L1456: AB63 = "2"
L1457: A64 = "Document level charge amount"
L1458: B64 = "The amount of a charge, without VAT."
L1459: C64 = "8.6 Charge amount, without VAT if charge is applied at document level"
L1460: D64 = "Charge at document level"
L1461: E64 = "BG-21"
L1462: F64 = "BT-99"
L1463: H64 = "cac:AllowanceCharge / cbc:Amount\n\nWith cbc:ChargeIndicator=\"true\""
L1464: I64 = "1..1 if its parent context exists"
L1465: J64 = "Amount"
L1466: L64 = "BR-36\nBR-DEC-05\n"
L1467: M64 = "BR-KSA-F-04\nBR-KSA-EN16931-03"
L1468: O64 = "C"
L1469: P64 = "C"
L1470: Q64 = "C"
L1471: R64 = "C"
L1472: S64 = "C"
L1473: T64 = "C"
L1474: U64 = "Up to 2 decimal places, Arabic numerals (EX: 123456)\nMaximum 14 characters"
L1475: V64 = "Required, if populated"
L1476: W64 = "Required, if populated"
L1477: Y64 = "-"
L1478: Z64 = "-"
L1479: AA64 = "-"
L1480: AB64 = "20"
L1481: A65 = "Currency for document level charge amount"
L1482: B65 = "Currency for document level charge amount"
L1483: C65 = "8.6 Charge amount, without VAT if charge is applied at document level"
L1484: D65 = "Charge at document level"
L1485: E65 = "BG-21"
L1486: F65 = "BT-5"
L1487: H65 = "cac:AllowanceCharge / cbc:Amount @currencyID"
L1488: I65 = "1..1 if its parent context exists"
L1489: J65 = "Code"
L1490: L65 = "BR-CL-03"
L1491: M65 = "BR-KSA-CL-02"
L1492: O65 = "C"
L1493: P65 = "C"
L1494: Q65 = "C"
L1495: R65 = "C"
L1496: S65 = "C"
L1497: T65 = "C"
L1498: V65 = "Required, if populated"
L1499: W65 = "Required, if populated"
L1500: Y65 = "-"
L1501: Z65 = "-"
L1502: AA65 = "-"
L1503: AB65 = "SAR"
L1504: A66 = "Document level charge base amount"
L1505: B66 = "The base amount  that may be used, in conjunction with the document level charge percentage to calculate the document level charge amount."
L1506: C66 = "NA"
L1507: D66 = "Charge at document level"
L1508: E66 = "BG-21"
L1509: F66 = "BT-100"
L1510: H66 = "cac:AllowanceCharge / cbc:BaseAmount\n\nWith cbc:ChargeIndicator=\"true\""
L1511: I66 = "0..1 "
L1512: J66 = "Amount"
L1513: L66 = "BR-DEC-06"
L1514: M66 = "BR-KSA-F-04 \nBR-KSA-EN16931-03\nBR-KSA-EN16931-04\nBR-KSA-EN16931-05"
L1515: O66 = "C"
L1516: P66 = "C"
L1517: Q66 = "C"
L1518: R66 = "C"
L1519: S66 = "C"
L1520: T66 = "C"
L1521: U66 = "Up to 2 decimal places, Arabic numerals (EX: 123456)\nMaximum 14 characters"
L1522: V66 = "Not Required"
L1523: W66 = "Not Required"
L1524: Y66 = "-"
L1525: Z66 = "-"
L1526: AA66 = "-"
L1527: AB66 = "1000"
L1528: A67 = "Currency for document level charge base amount"
L1529: B67 = "The currency of the document level charge base amount."
L1530: C67 = "NA"
L1531: D67 = "Charge at document level"
L1532: E67 = "BG-21"
L1533: F67 = "BT-5"
L1534: H67 = "cac:AllowanceCharge / cbc:BaseAmount @currencyID"
L1535: I67 = "1..1 if its parent context exists"
L1536: J67 = "Code"
L1537: L67 = "BR-CL-03\n"
L1538: M67 = "BR-KSA-CL-02"
L1539: O67 = "C"
L1540: P67 = "C"
L1541: Q67 = "C"
L1542: R67 = "C"
L1543: S67 = "C"
L1544: T67 = "C"
L1545: V67 = "Not Required"
L1546: W67 = "Not Required"
L1547: Y67 = "-"
L1548: Z67 = "-"
L1549: AA67 = "-"
L1550: AB67 = "SAR"
L1551: A68 = "Document level Charge VAT category code"
L1552: B68 = "A coded identification of what VAT category applies to the document level charge."
L1553: C68 = "NA"
L1554: D68 = "Charge at document level"
L1555: E68 = "BG-21"
L1556: F68 = "BT-102"
L1557: H68 = "cac:AllowanceCharge / cac:TaxCategory / cbc:ID\n\nWith cbc:ChargeIndicator=\"true\""
L1558: I68 = "1..1 if its parent context exists"
L1559: J68 = "Code"
L1560: L68 = "BR-37\nBR-CL-18"
L1561: M68 = "BR-KSA-18\n"
L1562: O68 = "C"
L1563: P68 = "C"
L1564: Q68 = "C"
L1565: R68 = "C"
L1566: S68 = "C"
L1567: T68 = "C"
L1568: U68 = "Subset of UNCL5305 as specified in 11.2.4 of the XML implementation standards "
L1569: V68 = "Not Required"
L1570: W68 = "Not Required"
L1571: Y68 = "-"
L1572: Z68 = "-"
L1573: AA68 = "-"
L1574: AB68 = "S"
L1575: A69 = "Document level Charge VAT rate"
L1576: B69 = "The VAT rate, represented as percentage that applies to the document level charge."
L1577: C69 = "NA"
L1578: D69 = "Charge at document level"
L1579: E69 = "BG-21"
L1580: F69 = "BT-103"
L1581: H69 = "cac:AllowanceCharge / cac:TaxCategory / cbc:Percent\n\nWith cbc:ChargeIndicator=\"true\""
L1582: I69 = "1..1 if its parent context exists"
L1583: J69 = "Percentage"
L1584: L69 = "BR-S-07\nBR-Z-07\nBR-E-07"
L1585: M69 = "BR-KSA-13\nBR-KSA-DEC-02"
L1586: O69 = "C"
L1587: P69 = "C"
L1588: Q69 = "C"
L1589: R69 = "C"
L1590: S69 = "C"
L1591: T69 = "C"
L1592: U69 = "Upto 2 decimal places, in Arabic numerals (EX: 123456)\nValue between 0.00 and 100.00"
L1593: V69 = "Not Required"
L1594: W69 = "Not Required"
L1595: Y69 = "-"
L1596: Z69 = "-"
L1597: AA69 = "-"
L1598: AB69 = "15"
L1599: A70 = "Reason for the document level charge"
L1600: B70 = "The reason of the document level charge"
L1601: C70 = "NA"
L1602: D70 = "Charge at document level"
L1603: E70 = "BG-21"
L1604: F70 = "BT-104"
L1605: H70 = "cac:AllowanceCharge / cbc:AllowanceChargeReason\n\nWith cbc:ChargeIndicator=\"true\""
L1606: I70 = "0..1\n"
L1607: J70 = "Text"
L1608: M70 = "BR-KSA-21\nBR-KSA-F-06"
L1609: O70 = "C"
L1610: P70 = "C"
L1611: Q70 = "C"
L1612: R70 = "C"
L1613: S70 = "C"
L1614: T70 = "C"
L1615: V70 = "Not Required"
L1616: W70 = "Not Required"
L1617: Y70 = 0
L1618: Z70 = 0
L1619: AA70 = "1,000 characters"
L1620: AB70 = "Cleaning"
L1621: A71 = "Code for the reason for document level charge"
L1622: B71 = "A reason code corresponding to the reason for the document-level charge."
L1623: C71 = "NA"
L1624: D71 = "Charge at document level"
L1625: E71 = "BG-21"
L1626: F71 = "BT-105"
L1627: H71 = "cac:AllowanceCharge / cbc:AllowanceChargeReasonCode\n\nWith cbc:ChargeIndicator=\"true\""
L1628: I71 = "0..1\n"
L1629: J71 = "Code"
L1630: M71 = "BR-KSA-19\nBR-KSA-CL-06"
L1631: O71 = "C"
L1632: P71 = "C"
L1633: Q71 = "C"
L1634: R71 = "C"
L1635: S71 = "C"
L1636: T71 = "C"
L1637: U71 = "Use the list of codes UNTDID 7161. The code for reason for an itemlevel Charge and the reason for item-level Charge must refer to the same reason for the Charge."
L1638: V71 = "Not Required"
L1639: W71 = "Not Required"
L1640: Y71 = "-"
L1641: Z71 = "-"
L1642: AA71 = "-"
L1643: AB71 = "CG"
L1644: A72 = "Tax scheme ID"
L1645: B72 = "Mandatory element. Use “VAT”"
L1646: C72 = "NA"
L1647: D72 = "Charge at document level"
L1648: E72 = "BG-21"
L1649: F72 = "KSA-21"
L1650: H72 = "cac:AllowanceCharge / cac:TaxCategory / cac:TaxScheme / cbc:ID"
L1651: I72 = "1..1 if its parent context exists"
L1652: J72 = "string"
L1653: O72 = "C"
L1654: P72 = "C"
L1655: Q72 = "C"
L1656: R72 = "C"
L1657: S72 = "C"
L1658: T72 = "C"
L1659: V72 = "Not Required"
L1660: W72 = "Not Required"
L1661: Y72 = "-"
L1662: Z72 = "-"
L1663: AA72 = "-"
L1664: AB72 = "VAT"
L1665: A73 = "Sum of Invoice line net amount"
L1666: B73 = "Sum of all Invoice line net amounts in the Invoice  without VAT"
L1667: C73 = "NA"
L1668: D73 = "Invoice total amounts - Sum of Invoice line net amount"
L1669: E73 = "BG-22"
L1670: F73 = "BT-106"
L1671: H73 = "cac:LegalMonetaryTotal / cbc:LineExtensionAmount"
L1672: I73 = "1..1"
L1673: J73 = "Amount"
L1674: L73 = "BR-CO-10\nBR-DEC-09"
L1675: M73 = "BR-KSA-F-04"
L1676: O73 = "M"
L1677: P73 = "M"
L1678: Q73 = "M"
L1679: R73 = "M"
L1680: S73 = "M"
L1681: T73 = "M"
L1682: U73 = "In Arabic numerals (The following numerals: 1234567890)"
L1683: V73 = "Not Required"
L1684: W73 = "Not Required"
L1685: Y73 = "-"
L1686: Z73 = "-"
L1687: AA73 = "-"
L1688: AB73 = "4200.00"
L1689: A74 = "Currency for sum of invoice line net amount"
L1690: B74 = "Currency for invoicetotal amount"
L1691: C74 = "NA"
L1692: D74 = "Invoice total amounts - Sum of Invoice line net amount"
L1693: E74 = "BG-22"
L1694: F74 = "BT-5"
L1695: H74 = "cac:LegalMonetaryTotal / cbc:LineExtensionAmount @currencyID"
L1696: I74 = "1..1"
L1697: J74 = "Code"
L1698: L74 = "BR-CL-03"
L1699: M74 = "BR-KSA-CL-02"
L1700: O74 = "M"
L1701: P74 = "M"
L1702: Q74 = "M"
L1703: R74 = "M"
L1704: S74 = "M"
L1705: T74 = "M"
L1706: V74 = "Not Required"
L1707: W74 = "Not Required"
L1708: Y74 = "-"
L1709: Z74 = "-"
L1710: AA74 = "-"
L1711: AB74 = "SAR"
L1712: A75 = "Sum of allowances on document level"
L1713: B75 = "Sum of all allowances on document level in the Invoice.\nAllowances on line level are included in the Invoice line net amount which is summed up into the Sum of Invoice line
L1714: net amount."
L1715: C75 = "NA"
L1716: D75 = "Sum of allowances (discounts) at document level"
L1717: E75 = "BG-22"
L1718: F75 = "BT-107"
L1719: H75 = "cac:LegalMonetaryTotal / cbc:AllowanceTotalAmount"
L1720: I75 = "0..1"
L1721: J75 = "Amount"
L1722: L75 = "BR-CO-11\nBR-DEC-10\n"
L1723: M75 = "BR-KSA-F-04"
L1724: O75 = "C"
L1725: P75 = "C"
L1726: Q75 = "C"
L1727: R75 = "C"
L1728: S75 = "C"
L1729: T75 = "C"
L1730: U75 = "In Arabic numerals (The following numerals: 1234567890)"
L1731: V75 = "Required, if populated"
L1732: W75 = "Required, if populated"
L1733: Y75 = "-"
L1734: Z75 = "-"
L1735: AA75 = "-"
L1736: AB75 = "300"
L1737: A76 = "Currency for sum of allowances on document level"
L1738: B76 = "Currency for invoice total amount without VAT"
L1739: C76 = "NA"
L1740: D76 = "Sum of allowances (discounts) at document level"
L1741: E76 = "BG-22"
L1742: F76 = "BT-5"
L1743: H76 = "cac:LegalMonetaryTotal / cbc:AllowanceTotalAmount @currencyID"
L1744: I76 = "1..1 if its parent context exists"
L1745: J76 = "Code"
L1746: L76 = "BR-CL-03"
L1747: M76 = "BR-KSA-CL-02"
L1748: O76 = "C"
L1749: P76 = "C"
L1750: Q76 = "C"
L1751: R76 = "C"
L1752: S76 = "C"
L1753: T76 = "C"
L1754: V76 = "Required, if populated"
L1755: W76 = "Required, if populated"
L1756: Y76 = "-"
L1757: Z76 = "-"
L1758: AA76 = "-"
L1759: AB76 = "SAR"
L1760: A77 = "Sum of charges on document level"
L1761: B77 = "Sum of all charges on document level in the Invoice.\nCharges on line level are included in the Invoice line net amount which is summed up into the Sum of Invoice line net
L1762: amount."
L1763: C77 = "NA"
L1764: D77 = "Sum of charges at document level"
L1765: E77 = "BG-22"
L1766: F77 = "BT-108"
L1767: H77 = "cac:LegalMonetaryTotal / cbc:ChargeTotalAmount"
L1768: I77 = "0..1"
L1769: J77 = "Amount"
L1770: L77 = "BR-CO-12\nBR-DEC-11"
L1771: M77 = "BR-KSA-F-04"
L1772: O77 = "C"
L1773: P77 = "C"
L1774: Q77 = "C"
L1775: R77 = "C"
L1776: S77 = "C"
L1777: T77 = "C"
L1778: U77 = "In Arabic numerals (The following numerals: 1234567890)"
L1779: V77 = "Required, if populated"
L1780: W77 = "Required, if populated"
L1781: Y77 = "-"
L1782: Z77 = "-"
L1783: AA77 = "-"
L1784: AB77 = "300"
L1785: A78 = "Currency for sum of charges on document level"
L1786: B78 = "Currency for invoice total amount without VAT"
L1787: C78 = "NA"
L1788: D78 = "Sum of charges at document level"
L1789: E78 = "BG-22"
L1790: F78 = "BT-5"
L1791: H78 = "cac:LegalMonetaryTotal / cbc:ChargeTotalAmount @currencyID"
L1792: I78 = "1..1 if its parent context exists"
L1793: J78 = "Code"
L1794: L78 = "BR-CL-03\n"
L1795: M78 = "BR-KSA-CL-02"
L1796: O78 = "C"
L1797: P78 = "C"
L1798: Q78 = "C"
L1799: R78 = "C"
L1800: S78 = "C"
L1801: T78 = "C"
L1802: V78 = "Required, if populated"
L1803: W78 = "Required, if populated"
L1804: Y78 = "-"
L1805: Z78 = "-"
L1806: AA78 = "-"
L1807: AB78 = "SAR"
L1808: A79 = "Invoice total amount without VAT"
L1809: B79 = "The total amount of the Invoice without VAT."
L1810: C79 = "8.3 Invoice Taxable Amount per rate or exemption  as per Article 53 of the VAT Implementing Regulation"
L1811: D79 = "Invoice total amounts - Total amount without VAT"
L1812: E79 = "BG-22"
L1813: F79 = "BT-109"
L1814: H79 = "cac:LegalMonetaryTotal / cbc:TaxExclusiveAmount"
L1815: I79 = "1..1"
L1816: J79 = "Amount"
L1817: L79 = "BR-13\nBR-CO-13\nBR-DEC-12"
L1818: M79 = "BR-KSA-F-04"
L1819: O79 = "M"
L1820: P79 = "M"
L1821: Q79 = "M"
L1822: R79 = "M"
L1823: S79 = "M"
L1824: T79 = "M"
L1825: U79 = "In Arabic numerals (The following numerals: 1234567890)"
L1826: V79 = "Required"
L1827: W79 = "Required"
L1828: Y79 = "-"
L1829: Z79 = "-"
L1830: AA79 = "-"
L1831: AB79 = "4000.00"
L1832: A80 = "Currency for invoice total amount without VAT"
L1833: B80 = "Currency for invoice total amount without VAT"
L1834: C80 = "8.3 Invoice Taxable Amount per rate or exemption  as per Article 53 of the VAT Implementing Regulation"
L1835: D80 = "Invoice total amounts - Total amount without VAT"
L1836: E80 = "BG-22"
L1837: F80 = "BT-5"
L1838: H80 = "cac:LegalMonetaryTotal / cbc:TaxExclusiveAmount @currencyID"
L1839: I80 = "1..1"
L1840: J80 = "Code"
L1841: L80 = "BR-CL-03"
L1842: M80 = "BR-KSA-CL-02"
L1843: O80 = "M"
L1844: P80 = "M"
L1845: Q80 = "M"
L1846: R80 = "M"
L1847: S80 = "M"
L1848: T80 = "M"
L1849: V80 = "Required"
L1850: W80 = "Required"
L1851: Y80 = "-"
L1852: Z80 = "-"
L1853: AA80 = "-"
L1854: AB80 = "SAR"
L1855: A81 = "Invoice total VAT amount"
L1856: B81 = "The total VAT amount for the Invoice.\nThe Invoice total VAT amount is the sum of all VAT category tax amounts."
L1857: C81 = "8.4 VAT Total as per Article 53(5)(j) of the VAT Implementing Regulation  OR\n8.4 VAT Total as per Article 53(8)(e) of the VAT Implementing Regulation"
L1858: D81 = "Invoice total amounts - Total VAT amount"
L1859: E81 = "BG-22"
L1860: F81 = "BT-110"
L1861: H81 = "cac:TaxTotal / cbc:TaxAmount"
L1862: I81 = "1..1"
L1863: J81 = "Amount"
L1864: L81 = "BR-CO-14\nBR-DEC-13"
L1865: M81 = "BR-KSA-EN16931-08\nBR-KSA-EN16931-09\nBR-KSA-F-04"
L1866: O81 = "M"
L1867: P81 = "M"
L1868: Q81 = "M"
L1869: R81 = "M"
L1870: S81 = "M"
L1871: T81 = "M"
L1872: U81 = "In Arabic numerals (The following numerals: 1234567890)"
L1873: V81 = "Required"
L1874: W81 = "Not Required"
L1875: Y81 = "-"
L1876: Z81 = "-"
L1877: AA81 = "-"
L1878: AB81 = "800.00"
L1879: A82 = "Currency for total VAT amount"
L1880: B82 = "Currency for total VAT amount"
L1881: C82 = "8.4 VAT Total as per Article 53(5)(j) of the VAT Implementing Regulation  OR\n8.4 VAT Total as per Article 53(8)(e) of the VAT Implementing Regulation"
L1882: D82 = "Invoice total amounts - Total VAT amount"
L1883: E82 = "BG-22"
L1884: F82 = "BT-5"
L1885: H82 = "cac:TaxTotal / cbc:TaxAmount @currencyID"
L1886: I82 = "1..1"
L1887: J82 = "Code"
L1888: L82 = "BR-CL-03"
L1889: M82 = "BR-KSA-CL-02"
L1890: O82 = "M"
L1891: P82 = "M"
L1892: Q82 = "M"
L1893: R82 = "M"
L1894: S82 = "M"
L1895: T82 = "M"
L1896: V82 = "Required"
L1897: W82 = "Not Required"
L1898: Y82 = "-"
L1899: Z82 = "-"
L1900: AA82 = "-"
L1901: AB82 = "SAR"
L1902: A83 = "Invoice total VAT amount in accounting currency"
L1903: B83 = "The VAT total amount expressed in the accounting currency accepted or required in the country of the Seller.\nTo be used when the VAT accounting currency (BT-6) differs from
L1904: the Invoice currency code (BT-5).\nThe VAT amount in accounting currency is not used in the calculation of the Invoice totals."
L1905: C83 = "8.4 VAT Total as per Article 53(5)(j) of the VAT Implementing Regulation  OR\n8.4 VAT Total as per Article 53(8)(e) of the VAT Implementing Regulation"
L1906: D83 = "Invoice total amounts - Total VAT amount in accounting currency"
L1907: E83 = "BG-22"
L1908: F83 = "BT-111"
L1909: H83 = "cac:TaxTotal / cbc:TaxAmount"
L1910: I83 = "1..1"
L1911: J83 = "Amount"
L1912: L83 = "BR-53\nBR-DEC-15"
L1913: M83 = "BR-KSA-EN16931-08\nBR-KSA-EN16931-09\nBR-KSA-F-04"
L1914: O83 = "C"
L1915: P83 = "C"
L1916: Q83 = "C"
L1917: R83 = "C"
L1918: S83 = "C"
L1919: T83 = "C"
L1920: V83 = "Required, if populated"
L1921: W83 = "Required, if populated"
L1922: Y83 = "-"
L1923: Z83 = "-"
L1924: AA83 = "-"
L1925: AB83 = "800.00"
L1926: A84 = "Currency for invoice total VAT amount in accounting currency"
L1927: B84 = "Currency for invoice total VAT amount in accounting currency"
L1928: C84 = "8.4 VAT Total as per Article 53(5)(j) of the VAT Implementing Regulation  OR\n8.4 VAT Total as per Article 53(8)(e) of the VAT Implementing Regulation"
L1929: D84 = "Invoice total amounts - Total VAT amount in accounting currency"
L1930: E84 = "BG-22"
L1931: F84 = "BT-6"
L1932: H84 = "cac:TaxTotal / cbc:TaxAmount @currencyID"
L1933: I84 = "1..1"
L1934: J84 = "Code"
L1935: L84 = "BR-CL-03"
L1936: M84 = "BR-KSA-CL-02"
L1937: O84 = "C"
L1938: P84 = "C"
L1939: Q84 = "C"
L1940: R84 = "C"
L1941: S84 = "C"
L1942: T84 = "C"
L1943: U84 = "In Arabic numerals (The following numerals: 1234567890)"
L1944: V84 = "Required, if populated"
L1945: W84 = "Required, if populated"
L1946: Y84 = "-"
L1947: Z84 = "-"
L1948: AA84 = "-"
L1949: AB84 = "SAR"
L1950: A85 = "Invoice total amount with VAT"
L1951: B85 = "The total amount of the Invoice with VAT.\nThe Invoice total amount with VAT is the Invoice total amount without VAT plus the Invoice total VAT amount."
L1952: C85 = "8.5 Invoice Gross Total (inclusive of VAT) OR\n8.5 Invoice Gross Total (inclusive of VAT) as per Article 53(8)(d) of the VAT Implementing Regulation\nIf VAT total is not
L1953: entered, Gross Total to be entered\nStatement - \"Amount includes VAT\""
L1954: D85 = "Invoice total amounts - Total amount with VAT"
L1955: E85 = "BG-22"
L1956: F85 = "BT-112"
L1957: H85 = "cac:LegalMonetaryTotal / cbc:TaxInclusiveAmount"
L1958: I85 = "1..1"
L1959: J85 = "Amount"
L1960: L85 = "BR-14\nBR-CO-15\nBR-DEC-14"
L1961: M85 = "BR-KSA-F-04"
L1962: O85 = "M"
L1963: P85 = "M"
L1964: Q85 = "M"
L1965: R85 = "M"
L1966: S85 = "M"
L1967: T85 = "M"
L1968: U85 = "In Arabic numerals (The following numerals: 1234567890)"
L1969: V85 = "Required"
L1970: W85 = "Required"
L1971: Y85 = "-"
L1972: Z85 = "-"
L1973: AA85 = "-"
L1974: AB85 = "4800.00"
L1975: A86 = "Currency for invoice total amount with VAT"
L1976: B86 = "Currency for invoice total amount with VAT"
L1977: C86 = "8.5 Invoice Gross Total (inclusive of VAT) OR\n8.5 Invoice Gross Total (inclusive of VAT) as per Article 53(8)(d) of the VAT Implementing Regulation\nIf VAT total is not
L1978: entered, Gross Total to be entered\nStatement - \"Amount includes VAT\""
L1979: D86 = "Invoice total amounts - Total amount with VAT"
L1980: E86 = "BG-22"
L1981: F86 = "BT-5"
L1982: H86 = "cac:LegalMonetaryTotal / cbc:TaxInclusiveAmount @currencyID"
L1983: I86 = "1..1"
L1984: J86 = "Code"
L1985: L86 = "BR-CL-03"
L1986: M86 = "BR-KSA-CL-02"
L1987: O86 = "M"
L1988: P86 = "M"
L1989: Q86 = "M"
L1990: R86 = "M"
L1991: S86 = "M"
L1992: T86 = "M"
L1993: V86 = "Required"
L1994: W86 = "Required"
L1995: Y86 = "-"
L1996: Z86 = "-"
L1997: AA86 = "-"
L1998: AB86 = "SAR"
L1999: A87 = "Pre-Paid amount"
L2000: B87 = "The sum of amounts which have been paid in advance including VAT.\nThis amount is subtracted from the invoice total amount with VAT to calculate the amount due for payment."
L2001: C87 = "8.7 Advanced payment adjustment amount (inclusive of VAT)"
L2002: D87 = "Invoice total amounts - Pre-Paid amount"
L2003: E87 = "BG-22"
L2004: F87 = "BT-113"
L2005: H87 = "cac:LegalMonetaryTotal / cbc:PrepaidAmount"
L2006: I87 = "0..1"
L2007: J87 = "Amount"
L2008: L87 = "BR-DEC-16"
L2009: M87 = "BR-KSA-73"
L2010: O87 = "O"
L2011: P87 = "O"
L2012: Q87 = "O"
L2013: R87 = "O"
L2014: S87 = "O"
L2015: T87 = "O"
L2016: U87 = "In Arabic numerals (The following numerals: 1234567890)"
L2017: V87 = "Required, if populated"
L2018: W87 = "Required, if populated"
L2019: Y87 = "-"
L2020: Z87 = "-"
L2021: AA87 = "-"
L2022: AB87 = "100"
L2023: A88 = "Currency for pre-paid amount"
L2024: B88 = "Currency for pre-paid amount"
L2025: C88 = "8.7 Advanced payment adjustment amount (inclusive of VAT)"
L2026: D88 = "Invoice total amounts - Pre-Paid amount"
L2027: E88 = "BG-22"
L2028: F88 = "BT-5"
L2029: H88 = "cac:LegalMonetaryTotal / cbc:PrepaidAmount @currencyID"
L2030: I88 = "1..1 if its parent context exists"
L2031: J88 = "Code"
L2032: L88 = "BR-CL-03"
L2033: M88 = "BR-KSA-CL-02"
L2034: O88 = "O"
L2035: P88 = "O"
L2036: Q88 = "O"
L2037: R88 = "O"
L2038: S88 = "O"
L2039: T88 = "O"
L2040: V88 = "Required, if populated"
L2041: W88 = "Required, if populated"
L2042: Y88 = "-"
L2043: Z88 = "-"
L2044: AA88 = "-"
L2045: AB88 = "SAR"
L2046: A89 = "Rounding amount"
L2047: B89 = "Amount which must be added to total in order to round off the payment amount."
L2048: C89 = "8.8 Rounding Amount"
L2049: D89 = "Invoice total amounts - Rounding Amount"
L2050: E89 = "BG-22"
L2051: F89 = "BT-114"
L2052: H89 = "cac:LegalMonetaryTotal/cbc:PayableRoundingAmount"
L2053: I89 = "0..1"
L2054: J89 = "Amount"
L2055: L89 = "BR-DEC-17"
L2056: O89 = "O"
L2057: P89 = "O"
L2058: Q89 = "O"
L2059: R89 = "O"
L2060: S89 = "O"
L2061: T89 = "O"
L2062: U89 = "In Arabic numerals (The following numerals: 1234567890)"
L2063: V89 = "Required, if populated"
L2064: W89 = "Required, if populated"
L2065: Y89 = "-"
L2066: Z89 = "-"
L2067: AA89 = "-"
L2068: AB89 = "0.04"
L2069: A90 = "Currency for Rounding amount"
L2070: B90 = "Currency for Rounding amount"
L2071: C90 = "8.8 Rounding Amount"
L2072: D90 = "Invoice total amounts - Rounding Amount"
L2073: E90 = "BG-22"
L2074: F90 = "BT-5"
L2075: H90 = "cac:LegalMonetaryTotal/cbc:PayableRoundingAmount @currencyID"
L2076: I90 = "1..1 if its parent context exists"
L2077: J90 = "Code"
L2078: L90 = "BR-CL-03"
L2079: M90 = "BR-KSA-CL-02"
L2080: O90 = "O"
L2081: P90 = "O"
L2082: Q90 = "O"
L2083: R90 = "O"
L2084: S90 = "O"
L2085: T90 = "O"
L2086: V90 = "Required, if populated"
L2087: W90 = "Required, if populated"
L2088: Y90 = "-"
L2089: Z90 = "-"
L2090: AA90 = "-"
L2091: AB90 = "SAR"
L2092: A91 = "Amount due for payment"
L2093: B91 = "The outstanding amount that is requested to be paid.\nThis amount is the Invoice total amount with VAT minus the pre-paid amount that has been paid in advance plus Rounding
L2094: Amount. The amount is zero in case of a fully paid Invoice. "
L2095: C91 = "8.9 Amount due for payment"
L2096: D91 = "Invoice total amounts - Payable amount"
L2097: E91 = "BG-22"
L2098: F91 = "BT-115"
L2099: H91 = "cac:LegalMonetaryTotal / cbc:PayableAmount"
L2100: I91 = "1..1"
L2101: J91 = "Amount"
L2102: L91 = "BR-15\nBR-CO-16\nBR-DEC-18"
L2103: O91 = "M"
L2104: P91 = "M"
L2105: Q91 = "M"
L2106: R91 = "M"
L2107: S91 = "M"
L2108: T91 = "M"
L2109: U91 = "In Arabic numerals (The following numerals: 1234567890)"
L2110: V91 = "Required, if advanced payment (BT-113) or rounding amount (BT-114) is populated "
L2111: W91 = "Required, if advanced payment (BT-113) or rounding amount (BT-114) is populated "
L2112: Y91 = "-"
L2113: Z91 = "-"
L2114: AA91 = "-"
L2115: AB91 = "4701.52"
L2116: A92 = "Currency for amount due for payment"
L2117: B92 = "Currency for amount due for payment"
L2118: C92 = "NA"
L2119: D92 = "Invoice total amounts - Payable amount"
L2120: E92 = "BG-22"
L2121: F92 = "BT-5"
L2122: H92 = "cac:LegalMonetaryTotal / cbc:PayableAmount @currencyID"
L2123: I92 = "1..1"
L2124: J92 = "Code"
L2125: L92 = "BR-CL-03"
L2126: M92 = "BR-KSA-CL-02"
L2127: O92 = "M"
L2128: P92 = "M"
L2129: Q92 = "M"
L2130: R92 = "M"
L2131: S92 = "M"
L2132: T92 = "M"
L2133: V92 = "Required, if advanced payment (BT-113) or rounding amount (BT-114) is populated "
L2134: W92 = "Required, if advanced payment (BT-113) or rounding amount (BT-114) is populated "
L2135: Y92 = "-"
L2136: Z92 = "-"
L2137: AA92 = "-"
L2138: AB92 = "SAR"
L2139: A93 = "VAT category taxable amount"
L2140: B93 = "Sum of all taxable amounts subject to a specific VAT category code and VAT category rate (if the VAT category rate is applicable).\n\nThe sum of Invoice line net amount
L2141: minus allowances on document level which are subject to a specific VAT category code and VAT category rate (if the VAT category rate is applicable)."
L2142: C93 = "NA"
L2143: D93 = "VAT breakdown"
L2144: E93 = "BG-23"
L2145: F93 = "BT-116"
L2146: H93 = "cac:TaxTotal / cac:TaxSubtotal / cbc:TaxableAmount"
L2147: I93 = "1..1"
L2148: J93 = "Amount"
L2149: L93 = "BR-45\nBR-DEC-19\nBR-S-08\nBR-E-08\nBR-Z-08\nBR-O-08\nBR-CO-18 "
L2150: M93 = "BR-KSA-F-04"
L2151: O93 = "M"
L2152: P93 = "M"
L2153: Q93 = "M"
L2154: R93 = "M"
L2155: S93 = "M"
L2156: T93 = "M"
L2157: U93 = "In Arabic numerals (The following numerals: 1234567890)"
L2158: V93 = "Not Required"
L2159: W93 = "Not Required"
L2160: Y93 = "-"
L2161: Z93 = "-"
L2162: AA93 = "-"
L2163: AB93 = "200"
L2164: A94 = "Currency for VAT category taxable amount"
L2165: B94 = "Currency for VAT category taxable amount"
L2166: C94 = "NA"
L2167: D94 = "VAT breakdown"
L2168: E94 = "BG-23"
L2169: F94 = "BT-5"
L2170: H94 = "cac:TaxTotal / cac:TaxSubtotal / cbc:TaxableAmount /@currencyID"
L2171: I94 = "1..1"
L2172: J94 = "Code"
L2173: L94 = "BR-CL-03"
L2174: M94 = "BR-KSA-CL-02"
L2175: O94 = "M"
L2176: P94 = "M"
L2177: Q94 = "M"
L2178: R94 = "M"
L2179: S94 = "M"
L2180: T94 = "M"
L2181: V94 = "Not Required"
L2182: W94 = "Not Required"
L2183: Y94 = "-"
L2184: Z94 = "-"
L2185: AA94 = "-"
L2186: AB94 = "SAR"
L2187: A95 = "VAT category tax amount"
L2188: B95 = "Calculated by multiplying the VAT category taxable amount with the VAT category rate for the relevant VAT category."
L2189: C95 = "NA"
L2190: D95 = "VAT breakdown"
L2191: E95 = "BG-23"
L2192: F95 = "BT-117"
L2193: H95 = "cac:TaxTotal / cac:TaxSubtotal / cbc:TaxAmount"
L2194: I95 = "1..1"
L2195: J95 = "Amount"
L2196: L95 = "BR-46\nBR-CO-17\nBR-S-09\nBR-Z-09\nBR-E-09\nBR-O-09\nBR-DEC-20\nBR-CO-18 "
L2197: M95 = "BR-KSA-F-04"
L2198: O95 = "M"
L2199: P95 = "M"
L2200: Q95 = "M"
L2201: R95 = "M"
L2202: S95 = "M"
L2203: T95 = "M"
L2204: U95 = "In Arabic numerals (The following numerals: 1234567890)"
L2205: V95 = "Not Required"
L2206: W95 = "Not Required"
L2207: Y95 = "-"
L2208: Z95 = "-"
L2209: AA95 = "-"
L2210: AB95 = "40"
L2211: A96 = "Currency for category tax amount"
L2212: B96 = "Currency for category tax amount"
L2213: C96 = "NA"
L2214: D96 = "VAT breakdown"
L2215: E96 = "BG-23"
L2216: F96 = "BT-5"
L2217: H96 = "cac:TaxTotal / cac:TaxSubtotal / cbc:TaxAmount /@currencyID"
L2218: I96 = "1..1"
L2219: J96 = "Code"
L2220: L96 = "BR-CL-03\nBR-CO-18 "
L2221: M96 = "BR-KSA-CL-02"
L2222: O96 = "M"
L2223: P96 = "M"
L2224: Q96 = "M"
L2225: R96 = "M"
L2226: S96 = "M"
L2227: T96 = "M"
L2228: V96 = "Not Required"
L2229: W96 = "Not Required"
L2230: Y96 = "-"
L2231: Z96 = "-"
L2232: AA96 = "-"
L2233: AB96 = "SAR"
L2234: A97 = "VAT category code"
L2235: B97 = "Coded identification of a VAT category."
L2236: C97 = "NA"
L2237: D97 = "VAT breakdown"
L2238: E97 = "BG-23"
L2239: F97 = "BT-118"
L2240: H97 = "cac:TaxTotal / cac:TaxSubtotal / cac:TaxCategory / cbc:ID"
L2241: I97 = "1..1"
L2242: J97 = "Code"
L2243: L97 = "BR-47\nBR-Z-01\nBR-E-01\nBR-O-01\nBR-CO-18\nBR-CL-18"
L2244: M97 = "BR-KSA-18"
L2245: O97 = "M"
L2246: P97 = "M"
L2247: Q97 = "M"
L2248: R97 = "M"
L2249: S97 = "M"
L2250: T97 = "M"
L2251: U97 = "Subset of UNCL5305 as specified in 11.2.4 of the XML implementation standards "
L2252: V97 = "Not Required"
L2253: W97 = "Not Required"
L2254: Y97 = "-"
L2255: Z97 = "-"
L2256: AA97 = "-"
L2257: AB97 = "S"
L2258: A98 = "VAT category rate"
L2259: B98 = "The VAT rate, represented as percentage that applies for the relevant VAT category."
L2260: C98 = "NA"
L2261: D98 = "VAT breakdown"
L2262: E98 = "BG-23"
L2263: F98 = "BT-119"
L2264: H98 = "cac:TaxTotal / cac:TaxSubtotal / cac:TaxCategory / cbc:Percent"
L2265: I98 = "1..1"
L2266: J98 = "Percentage"
L2267: L98 = "BR-48\nBR-CO-18"
L2268: M98 = "BR-KSA-DEC-02"
L2269: O98 = "C"
L2270: P98 = "C"
L2271: Q98 = "C"
L2272: R98 = "C"
L2273: S98 = "C"
L2274: T98 = "C"
L2275: U98 = "Upto 2 decimal places, in Arabic numerals (EX: 123456)\nValue between 0.00 and 100.00"
L2276: V98 = "Not Required"
L2277: W98 = "Not Required"
L2278: Y98 = "-"
L2279: Z98 = "-"
L2280: AA98 = "-"
L2281: AB98 = "20.00"
L2282: A99 = "VAT exemption reason code"
L2283: B99 = "A coded statement of the reason for why the amount is exempted from VAT."
L2284: C99 = "NA"
L2285: D99 = "VAT breakdown"
L2286: E99 = "BG-23"
L2287: F99 = "BT-121"
L2288: H99 = "cac:TaxTotal / cac:TaxSubtotal / cac:TaxCategory / cbc:TaxExemptionReasonCode"
L2289: I99 = "0..1"
L2290: J99 = "Code"
L2291: L99 = "BR-S-10"
L2292: M99 = "BR-KSA-23\nBR-KSA-24\nBR-KSA-69\nBR-KSA-CL-04"
L2293: O99 = "C"
L2294: P99 = "C"
L2295: Q99 = "C"
L2296: R99 = "C"
L2297: S99 = "C"
L2298: T99 = "C"
L2299: V99 = "Not Required"
L2300: W99 = "Not Required"
L2301: Y99 = "-"
L2302: Z99 = "-"
L2303: AA99 = "-"
L2304: A100 = "VAT exemption reason text"
L2305: B100 = "A textual statement of the reason why the amount is exempted from VAT or why no VAT is being charged"
L2306: C100 = "11.1 Where Tax is not charged at the standard rate, this field should have a narration “Tax treatment applied to the supply” as per Article 53 of the VAT Implementing
L2307: Regulation"
L2308: D100 = "VAT breakdown"
L2309: E100 = "BG-23"
L2310: F100 = "BT-120"
L2311: H100 = "cac:TaxTotal / cac:TaxSubtotal /cac:TaxCategory / cbc:TaxExemptionReason"
L2312: I100 = "0..1"
L2313: J100 = "Text"
L2314: L100 = "BR-S-10"
L2315: M100 = "BR-KSA-83\nBR-KSA-F-06"
L2316: O100 = "C"
L2317: P100 = "C"
L2318: Q100 = "C"
L2319: R100 = "C"
L2320: S100 = "C"
L2321: T100 = "C"
L2322: V100 = "Required"
L2323: W100 = "Not Required"
L2324: Y100 = "1 character"
L2325: Z100 = "1 character"
L2326: AA100 = "1,000 characters"
L2327: AB100 = "Exemption reason"
L2328: A101 = "Tax scheme ID"
L2329: B101 = "Mandatory element. Use “VAT”"
L2330: C101 = "NA"
L2331: D101 = "VAT breakdown"
L2332: E101 = "BG-23"
L2333: F101 = "KSA-21"
L2334: H101 = "cac:TaxTotal / cac:TaxSubtotal / cac:TaxCategory / cac:TaxScheme / cbc:ID"
L2335: I101 = "1..1"
L2336: J101 = "string"
L2337: L101 = "BR-CO-18 "
L2338: O101 = "M"
L2339: P101 = "M"
L2340: Q101 = "M"
L2341: R101 = "M"
L2342: S101 = "M"
L2343: T101 = "M"
L2344: V101 = "Not Required"
L2345: W101 = "Not Required"
L2346: Y101 = "-"
L2347: Z101 = "-"
L2348: AA101 = "-"
L2349: AB101 = "VAT"
L2350: A102 = "Invoice line identifier"
L2351: B102 = "A unique identifier for the individual line within the Invoice. \nThis value should be only numeric value between 1 and 999,999"
L2352: C102 = "NA"
L2353: D102 = "Line items - ID"
L2354: E102 = "BG-25"
L2355: F102 = "BT-126"
L2356: H102 = "cac:InvoiceLine /  cbc:ID"
L2357: I102 = "1..1"
L2358: J102 = "Identifier"
L2359: L102 = "BR-21\nBR-16"
L2360: M102 = "BR-KSA-F-06"
L2361: O102 = "M"
L2362: P102 = "M"
L2363: Q102 = "M"
L2364: R102 = "M"
L2365: S102 = "M"
L2366: T102 = "M"
L2367: U102 = "numeric"
L2368: V102 = "Not Required"
L2369: W102 = "Not Required"
L2370: Y102 = "1 character"
L2371: Z102 = "1 character"
L2372: AA102 = "6 characters"
L2373: AB102 = "1"
L2374: A103 = "Prepayment ID"
L2375: B103 = "The sequential number (Invoice number BT-1) of the associated Prepayment invoice(s)."
L2376: C103 = "NA"
L2377: D103 = "Reference to prepayment invoice(s)"
L2378: F103 = "KSA-26"
L2379: H103 = "cac:InvoiceLine / cac:DocumentReference / cbc:ID"
L2380: I103 = "1..1 if its parent context exists"
L2381: J103 = "Text"
L2382: L103 = "_"
L2383: M103 = "BR-KSA-73\n"
L2384: O103 = "C"
L2385: P103 = "C"
L2386: Q103 = "C"
L2387: R103 = "C"
L2388: S103 = "C"
L2389: T103 = "C"
L2390: V103 = "Not required"
L2391: W103 = "Not required"
L2392: Y103 = "-"
L2393: Z103 = "-"
L2394: AA103 = "-"
L2395: AB103 = "12345678"
L2396: A104 = "Prepayment UUID"
L2397: B104 = "\nA unique reference identifying the invoice (KSA-1) of the associated Prepayment invoice(s)."
L2398: C104 = "NA"
L2399: D104 = "Reference to prepayment invoice(s)"
L2400: F104 = "KSA-27"
L2401: H104 = "cac:InvoiceLine / cac:DocumentReference / cbc:UUID"
L2402: I104 = "0..1"
L2403: J104 = "Identifier"
L2404: L104 = "_"
L2405: M104 = "BR-KSA-73\n"
L2406: O104 = "O"
L2407: P104 = "O"
L2408: Q104 = "O"
L2409: R104 = "O"
L2410: S104 = "O"
L2411: T104 = "O"
L2412: V104 = "Not required"
L2413: W104 = "Not required"
L2414: Y104 = "-"
L2415: Z104 = "-"
L2416: AA104 = "-"
L2417: AB104 = "3cf5ee18-ee25-44ea-a444-2c37ba7f28be"
L2418: A105 = "Prepayment Issue Date"
L2419: B105 = "Issue Date (BT-2) of the associated Prepayment invoice(s)."
L2420: C105 = "NA"
L2421: D105 = "Reference to prepayment invoice(s)"
L2422: F105 = "KSA-28"
L2423: H105 = "cac:InvoiceLine / cac:DocumentReference / cbc:IssueDate"
L2424: I105 = "1..1 if its parent context exists"
L2425: J105 = "Date"
L2426: L105 = "_"
L2427: M105 = "BR-KSA-73\nBR-KSA-F-01"
L2428: O105 = "C"
L2429: P105 = "C"
L2430: Q105 = "C"
L2431: R105 = "C"
L2432: S105 = "C"
L2433: T105 = "C"
L2434: V105 = "Not required"
L2435: W105 = "Not required"
L2436: Y105 = "-"
L2437: Z105 = "-"
L2438: AA105 = "-"
L2439: AB105 = "2021-02-28"
L2440: A106 = "Prepayment Issue Time"
L2441: B106 = "Issue Time (KSA-25) of the associated Prepayment invoice(s)."
L2442: C106 = "NA"
L2443: D106 = "Reference to prepayment invoice(s)"
L2444: F106 = "KSA-29"
L2445: H106 = "cac:InvoiceLine / cac:DocumentReference / cbc:IssueTime"
L2446: I106 = "1..1 if its parent context exists"
L2447: J106 = "Time"
L2448: L106 = "_"
L2449: M106 = "BR-KSA-73\nBR-KSA-F-05"
L2450: O106 = "C"
L2451: P106 = "C"
L2452: Q106 = "C"
L2453: R106 = "C"
L2454: S106 = "C"
L2455: T106 = "C"
L2456: V106 = "Not required"
L2457: W106 = "Not required"
L2458: Y106 = "-"
L2459: Z106 = "-"
L2460: AA106 = "-"
L2461: AB106 = "18:50:30"
L2462: A107 = "Prepayment Document Type Code"
L2463: B107 = "Invoice type code (BT-3) of the associated Prepayment invoice(s). The only acceptable value is '386'."
L2464: C107 = "NA"
L2465: D107 = "Reference to prepayment invoice(s)"
L2466: F107 = "KSA-30"
L2467: H107 = "cac:InvoiceLine / cac:DocumentReference / cbc:DocumentTypeCode"
L2468: I107 = "1..1 if its parent context exists"
L2469: J107 = "String"
L2470: L107 = "_"
L2471: M107 = "BR-KSA-73\nBR-KSA-74"
L2472: O107 = "C"
L2473: P107 = "C"
L2474: Q107 = "C"
L2475: R107 = "C"
L2476: S107 = "C"
L2477: T107 = "C"
L2478: V107 = "Not required"
L2479: W107 = "Not required"
L2480: Y107 = "-"
L2481: Z107 = "-"
L2482: AA107 = "-"
L2483: AB107 = "386"
L2484: A108 = "Invoiced quantity"
L2485: B108 = "The quantity of items (goods or services) that is charged in the Invoice line."
L2486: C108 = "7.4 Quantity as per Article 53 of the VAT Implementing Regulation"
L2487: D108 = "Line items - Quantity"
L2488: E108 = "BG-25"
L2489: F108 = "BT-129"
L2490: H108 = "cac:InvoiceLine / cbc:InvoicedQuantity"
L2491: I108 = "0..1"
L2492: J108 = "Quantity"
L2493: L108 = "BR-22"
L2494: M108 = "BR-KSA-F-04"
L2495: O108 = "M"
L2496: P108 = "M"
L2497: Q108 = "M"
L2498: R108 = "M"
L2499: S108 = "M"
L2500: T108 = "M"
L2501: U108 = "In Arabic numerals (The following numerals: 1234567890)"
L2502: V108 = "Required"
L2503: W108 = "Required"
L2504: Y108 = "-"
L2505: Z108 = "-"
L2506: AA108 = "-"
L2507: AB108 = "4"
L2508: A109 = "Invoiced quantity unit of measure"
L2509: B109 = "The unit of measure that applies to the invoiced quantity."
L2510: C109 = "7.4 Quantity as per Article 53 of the VAT Implementing Regulation"
L2511: D109 = "Line items - Quantity"
L2512: E109 = "BG-25"
L2513: F109 = "BT-130"
L2514: H109 = "cac:InvoiceLine / cbc:InvoicedQuantity @ unitCode"
L2515: I109 = "0..1"
L2516: J109 = "string"
L2517: M109 = "BR-KSA-F-06"
L2518: O109 = "O"
L2519: P109 = "O"
L2520: Q109 = "O"
L2521: R109 = "O"
L2522: S109 = "O"
L2523: T109 = "O"
L2524: U109 = "Units of measurement code are recommended to be from UN/ECE Recommendation 20, Revision 16 (2020)"
L2525: V109 = "Not Required"
L2526: W109 = "Not Required"
L2527: Y109 = "0 characters"
L2528: Z109 = "0 characters"
L2529: AA109 = "127 characters"
L2530: AB109 = "PCE"
L2531: A110 = "Invoice line net amount"
L2532: B110 = "The total amount of the Invoice line, including allowances (discounts). It is the item net price multiplied with the quantity.\nThe amount is “net” without VAT."
L2533: C110 = "7.7 Subtotal (exclusive of VAT)"
L2534: D110 = "Line items - Line extension amount"
L2535: E110 = "BG-25"
L2536: F110 = "BT-131"
L2537: H110 = "cac:InvoiceLine  / cbc:LineExtensionAmount "
L2538: I110 = "1..1"
L2539: J110 = "Amount"
L2540: L110 = "BR-24\nBR-DEC-23"
L2541: M110 = "BR-KSA-EN16931-11\nBR-KSA-F-04\nBR-KSA-82"
L2542: O110 = "M"
L2543: P110 = "M"
L2544: Q110 = "M"
L2545: R110 = "M"
L2546: S110 = "M"
L2547: T110 = "M"
L2548: U110 = "Up to 2 decimal places, Arabic numerals (EX: 123456)\nMaximum 14 characters"
L2549: V110 = "Required"
L2550: W110 = "Not Required"
L2551: Y110 = "-"
L2552: Z110 = "-"
L2553: AA110 = "-"
L2554: AB110 = "2000"
L2555: A111 = "Currency for invoice line net amount"
L2556: B111 = "Currency for invoice line net amount"
L2557: C111 = "7.7 Subtotal (exclusive of VAT)"
L2558: D111 = "Line items - Line extension amount"
L2559: E111 = "BG-25"
L2560: F111 = "BT-5"
L2561: H111 = "cac:InvoiceLine  / cbc:LineExtensionAmount @currencyID"
L2562: I111 = "1..1"
L2563: J111 = "Code"
L2564: L111 = "BR-CL-03"
L2565: M111 = "BR-KSA-CL-02"
L2566: O111 = "M"
L2567: P111 = "M"
L2568: Q111 = "M"
L2569: R111 = "M"
L2570: S111 = "M"
L2571: T111 = "M"
L2572: V111 = "Required"
L2573: W111 = "Not Required"
L2574: Y111 = "-"
L2575: Z111 = "-"
L2576: AA111 = "-"
L2577: AB111 = "SAR"
L2578: A112 = "Invoice line allowance indicator"
L2579: B112 = "An indicator that this AllowanceCharge describes a discount.\nThe value of this tag indicating discount (Allowance) must be \"false\"."
L2580: C112 = "NA"
L2581: D112 = "Line items - Allowance (discount) at line level"
L2582: E112 = "BG-27"
L2583: F112 = " -"
L2584: H112 = "cac:InvoiceLine / cac:AllowanceCharge / cbc:ChargeIndicator"
L2585: I112 = "1..1 if its parent context exists"
L2586: J112 = "boolean"
L2587: M112 = "BR-KSA-F-02"
L2588: O112 = "C"
L2589: P112 = "C"
L2590: Q112 = "C"
L2591: R112 = "C"
L2592: S112 = "C"
L2593: T112 = "C"
L2594: V112 = "Not Required"
L2595: W112 = "Not Required"
L2596: Y112 = "-"
L2597: Z112 = "-"
L2598: AA112 = "-"
L2599: AB112 = "Fixed value \"false\""
L2600: A113 = "Invoice line allowance percentage"
L2601: B113 = "The percentage that may be used, in conjunction with the Invoice line allowance base amount, to calculate the Invoice line allowance amount."
L2602: C113 = "7.5 Discount or rebate percentage, if discount is provided at line item level"
L2603: D113 = "Line items - Allowance (discount) at line level"
L2604: E113 = "BG-27"
L2605: F113 = "BT-138"
L2606: H113 = "cac:InvoiceLine / cac:AllowanceCharge / cbc:MultiplierFactorNumeric\n\nWith cbc:ChargeIndicator=\"false\""
L2607: I113 = "0..1"
L2608: J113 = "Percentage"
L2609: M113 = "BR-KSA-DEC-01\nBR-KSA-EN16931-03\nBR-KSA-EN16931-05\nBR-KSA-EN16931-04\n"
L2610: O113 = "C"
L2611: P113 = "C"
L2612: Q113 = "C"
L2613: R113 = "C"
L2614: S113 = "C"
L2615: T113 = "C"
L2616: U113 = "Upto 2 decimal places, in Arabic numerals (EX: 123456)\nValue between 0.00 and 100.00"
L2617: V113 = "Not Required"
L2618: W113 = "Not Required"
L2619: Y113 = "-"
L2620: Z113 = "-"
L2621: AA113 = "-"
L2622: AB113 = "20.00"
L2623: A114 = "Reason for the invoice line allowance "
L2624: B114 = "The reason for allowance on line item-level"
L2625: C114 = "NA"
L2626: D114 = "Line items - Allowance (discount) at line level"
L2627: E114 = "BG-27"
L2628: F114 = "BT-139"
L2629: H114 = "cac:InvoiceLine / cac:AllowanceCharge / cbc:AllowanceChargeReason\n\nWith cbc:ChargeIndicator=\"false\""
L2630: I114 = "0..1\n"
L2631: J114 = "Text"
L2632: M114 = "BR-KSA-F-06"
L2633: O114 = "O"
L2634: P114 = "O"
L2635: Q114 = "O"
L2636: R114 = "O"
L2637: S114 = "O"
L2638: T114 = "O"
L2639: V114 = "Not Required"
L2640: W114 = "Not Required"
L2641: Y114 = 0
L2642: Z114 = 0
L2643: AA114 = "1,000 characters"
L2644: AB114 = "Discount"
L2645: A115 = "Code for the reason for invoice line allowance"
L2646: B115 = "A reason code corresponding to the reason for allowance on line item-level"
L2647: C115 = "NA"
L2648: D115 = "Line items - Allowance (discount) at line level"
L2649: E115 = "BG-27"
L2650: F115 = "BT-140"
L2651: H115 = "cac:InvoiceLine / cac:AllowanceCharge / cbc:AllowanceChargeReasonCode\n\nWith cbc:ChargeIndicator=\"false\""
L2652: I115 = "0..1\n"
L2653: J115 = "Code"
L2654: O115 = "O"
L2655: P115 = "O"
L2656: Q115 = "O"
L2657: R115 = "O"
L2658: S115 = "O"
L2659: T115 = "O"
L2660: U115 = "Use UNTDID 5189 code list entries. The code which describes reason for the document-level discount, and the reason for the document-level discount must apply to the same
L2661: document-level discount reason."
L2662: V115 = "Not Required"
L2663: W115 = "Not Required"
L2664: Y115 = "-"
L2665: Z115 = "-"
L2666: AA115 = "-"
L2667: AB115 = "95"
L2668: A116 = "Invoice line allowance amount (discount or rebate amount)"
L2669: B116 = "The amount of an allowance, without VAT."
L2670: C116 = "7.6 Discount or rebate amount, if discount is provided at line item level as per Article 53(5)(h) of the VAT Implementing Regulation"
L2671: D116 = "Line items - Allowance (discount) at line level"
L2672: E116 = "BG-27"
L2673: F116 = "BT-136"
L2674: H116 = "cac:InvoiceLine / cac:AllowanceCharge / cbc:Amount\n\nWith cbc:ChargeIndicator=\"false\""
L2675: I116 = "1..1 if its parent context exists"
L2676: J116 = "Amount"
L2677: L116 = "BR-41\nBR-DEC-24"
L2678: M116 = "BR-KSA-F-04\nBR-KSA-EN16931-03\nBR-KSA-82"
L2679: O116 = "C"
L2680: P116 = "C"
L2681: Q116 = "C"
L2682: R116 = "C"
L2683: S116 = "C"
L2684: T116 = "C"
L2685: U116 = "Up to 2 decimal places, Arabic numerals (EX: 123456)\nMaximum 14 characters"
L2686: V116 = "Required, if populated"
L2687: W116 = "Required, if populated"
L2688: Y116 = "-"
L2689: Z116 = "-"
L2690: AA116 = "-"
L2691: AB116 = "24.34"
L2692: A117 = "Currency for line allowance amount"
L2693: B117 = "Currency for line allowance amount"
L2694: C117 = "7.6 Discount or rebate amount, if discount is provided at line item level as per Article 53(5)(h) of the VAT Implementing Regulation"
L2695: D117 = "Line items - Allowance (discount) at line level"
L2696: E117 = "BG-27"
L2697: F117 = "BT-5"
L2698: H117 = "cac:InvoiceLine / cac:AllowanceCharge / cbc:Amount @currencyID"
L2699: I117 = "1..1 if its parent context exists"
L2700: J117 = "Code"
L2701: L117 = "BR-CL-03"
L2702: M117 = "BR-KSA-CL-02"
L2703: O117 = "C"
L2704: P117 = "C"
L2705: Q117 = "C"
L2706: R117 = "C"
L2707: S117 = "C"
L2708: T117 = "C"
L2709: V117 = "Required, if populated"
L2710: W117 = "Required, if populated"
L2711: Y117 = "-"
L2712: Z117 = "-"
L2713: AA117 = "-"
L2714: AB117 = "SAR"
L2715: A118 = "Invoice line allowance base amount"
L2716: B118 = "The base amount that may be used, in conjunction with the Invoice line allowance percentage, to calculate the Invoice line allowance amount."
L2717: C118 = "7.5 Discount or rebate percentage, if discount is provided at line item level"
L2718: D118 = "Line items - Allowance (discount) at line level"
L2719: E118 = "BG-27"
L2720: F118 = "BT-137"
L2721: H118 = "cac:InvoiceLine / cac:AllowanceCharge / cbc:BaseAmount\n\n\nWith cbc:ChargeIndicator=\"false\""
L2722: I118 = "0..1 "
L2723: J118 = "Amount"
L2724: L118 = "BR-DEC-25"
L2725: M118 = "BR-KSA-F-04\nBR-KSA-EN16931-03\nBR-KSA-EN16931-04\nBR-KSA-EN16931-05"
L2726: O118 = "C"
L2727: P118 = "C"
L2728: Q118 = "C"
L2729: R118 = "C"
L2730: S118 = "C"
L2731: T118 = "C"
L2732: U118 = "Up to 2 decimal places, Arabic numerals (EX: 123456)\nMaximum 14 characters"
L2733: V118 = "Not Required"
L2734: W118 = "Not Required"
L2735: Y118 = "-"
L2736: Z118 = "-"
L2737: AA118 = "-"
L2738: AB118 = "120.34"
L2739: A119 = "Currency for invoice line allowance base amount"
L2740: B119 = "Currency for invoice line allowance base amount"
L2741: C119 = "7.5 Discount or rebate percentage, if discount is provided at line item level"
L2742: D119 = "Line items - Allowance (discount) at line level"
L2743: E119 = "BG-27"
L2744: F119 = "BT-5"
L2745: H119 = "cac:InvoiceLine / cac:AllowanceCharge / cbc:BaseAmount @currencyID"
L2746: I119 = "1..1 if its parent context exists"
L2747: J119 = "Code"
L2748: L119 = "BR-CL-03"
L2749: M119 = "BR-KSA-CL-02"
L2750: O119 = "C"
L2751: P119 = "C"
L2752: Q119 = "C"
L2753: R119 = "C"
L2754: S119 = "C"
L2755: T119 = "C"
L2756: V119 = "Not Required"
L2757: W119 = "Not Required"
L2758: Y119 = "-"
L2759: Z119 = "-"
L2760: AA119 = "-"
L2761: AB119 = "SAR"
L2762: A120 = "Invoice line Charge indicator"
L2763: B120 = "An indicator that this AllowanceCharge describes a Charge.\nThe value of this tag indicating Charge (Allowance) must be \"true\"."
L2764: C120 = "NA"
L2765: D120 = "Line items - Charge at line level"
L2766: E120 = "BG-28"
L2767: F120 = " -"
L2768: H120 = "cac:InvoiceLine / cac:AllowanceCharge / cbc:ChargeIndicator"
L2769: I120 = "1..1 if its parent context exists"
L2770: J120 = "boolean"
L2771: M120 = "BR-KSA-F-02"
L2772: O120 = "C"
L2773: P120 = "C"
L2774: Q120 = "C"
L2775: R120 = "C"
L2776: S120 = "C"
L2777: T120 = "C"
L2778: V120 = "Not Required"
L2779: W120 = "Not Required"
L2780: Y120 = "-"
L2781: Z120 = "-"
L2782: AA120 = "-"
L2783: AB120 = "Fixed value \"true\""
L2784: A121 = "Invoice line charge percentage"
L2785: B121 = "The percentage that may be used, in conjunction with the Invoice line charge base amount, to calculate the Invoice line charge amount "
L2786: C121 = "NA"
L2787: D121 = "Line items - Charge at line level"
L2788: E121 = "BG-28"
L2789: F121 = "BT-143"
L2790: H121 = "cac:InvoiceLine / cac:AllowanceCharge / cbc:MultiplierFactorNumeric\n\n\nWith cbc:ChargeIndicator=\"true\""
L2791: I121 = "0..1"
L2792: J121 = "Percentage"
L2793: M121 = "BR-KSA-EN16931-03\nBR-KSA-EN16931-04\nBR-KSA-EN16931-05\n"
L2794: O121 = "C"
L2795: P121 = "C"
L2796: Q121 = "C"
L2797: R121 = "C"
L2798: S121 = "C"
L2799: T121 = "C"
L2800: U121 = "Upto 2 decimal places, in Arabic numerals (EX: 123456)\nValue between 0.00 and 100.00"
L2801: V121 = "Not Required"
L2802: W121 = "Not Required"
L2803: Y121 = "-"
L2804: Z121 = "-"
L2805: AA121 = "-"
L2806: AB121 = "2"
L2807: A122 = "Invoice line charge amount "
L2808: B122 = "The amount of a charge, without VAT."
L2809: C122 = "7.12 Charge amount, without VAT if charge is provided at line item level"
L2810: D122 = "Line items - Charge at line level"
L2811: E122 = "BG-28"
L2812: F122 = "BT-141"
L2813: H122 = "cac:InvoiceLine / cac:AllowanceCharge / cbc:Amount\n\n\nWith cbc:ChargeIndicator=\"true\""
L2814: I122 = "1..1 if its parent context exists"
L2815: J122 = "Amount"
L2816: L122 = "BR-43\nBR-DEC-27"
L2817: M122 = "BR-KSA-F-04 \nBR-KSA-EN16931-03\nBR-KSA-82\n"
L2818: O122 = "C"
L2819: P122 = "C"
L2820: Q122 = "C"
L2821: R122 = "C"
L2822: S122 = "C"
L2823: T122 = "C"
L2824: U122 = "Up to 2 decimal places, Arabic numerals (EX: 123456)\nMaximum 14 characters"
L2825: V122 = "Required, if populated"
L2826: W122 = "Required, if populated"
L2827: Y122 = "-"
L2828: Z122 = "-"
L2829: AA122 = "-"
L2830: AB122 = "20"
L2831: A123 = "Currency for Invoice line charge amount"
L2832: B123 = "The currency of the Invoice line charge amount"
L2833: C123 = "7.12 Charge amount, without VAT if charge is provided at line item level"
L2834: D123 = "Line items - Charge at line level"
L2835: E123 = "BG-28"
L2836: F123 = "BT-5"
L2837: H123 = "cac:InvoiceLine / cac:AllowanceCharge / cbc:Amount @currencyID"
L2838: I123 = "1..1 if its parent context exists"
L2839: J123 = "Code"
L2840: L123 = "BR-CL-03"
L2841: M123 = "BR-KSA-CL-02"
L2842: O123 = "C"
L2843: P123 = "C"
L2844: Q123 = "C"
L2845: R123 = "C"
L2846: S123 = "C"
L2847: T123 = "C"
L2848: V123 = "Required, if populated"
L2849: W123 = "Required, if populated"
L2850: Y123 = "-"
L2851: Z123 = "-"
L2852: AA123 = "-"
L2853: AB123 = "SAR"
L2854: A124 = "Invoice line charge base amount"
L2855: B124 = "The base amount that may be used, in conjunction with the invoice line charge percentage to calculate the Invoice line charge amount."
L2856: C124 = "NA"
L2857: D124 = "Line items - Charge at line level"
L2858: E124 = "BG-28"
L2859: F124 = "BT-142"
L2860: H124 = "cac:InvoiceLine / cac:AllowanceCharge / cbc:BaseAmount\n\n\nWith cbc:ChargeIndicator=\"true\""
L2861: I124 = "0..1"
L2862: J124 = "Amount"
L2863: L124 = "BR-DEC-28"
L2864: M124 = "BR-KSA-F-04 \nBR-KSA-EN16931-03\nBR-KSA-EN16931-04\nBR-KSA-EN16931-05"
L2865: O124 = "C"
L2866: P124 = "C"
L2867: Q124 = "C"
L2868: R124 = "C"
L2869: S124 = "C"
L2870: T124 = "C"
L2871: U124 = "Up to 2 decimal places, Arabic numerals (EX: 123456)\nMaximum 14 characters"
L2872: V124 = "Not Required"
L2873: W124 = "Not Required"
L2874: Y124 = "-"
L2875: Z124 = "-"
L2876: AA124 = "-"
L2877: AB124 = "1000"
L2878: A125 = "Currency for invoice line charge base amount"
L2879: B125 = "The currency of the invoice line charge base amount"
L2880: C125 = "NA"
L2881: D125 = "Line items - Charge at line level"
L2882: E125 = "BG-28"
L2883: F125 = "BT-5"
L2884: H125 = "cac:InvoiceLine / cac:AllowanceCharge / cbc:BaseAmount @currencyID"
L2885: I125 = "1..1 if its parent context exists"
L2886: J125 = "Code"
L2887: L125 = "BR-CL-03"
L2888: M125 = "BR-KSA-CL-02"
L2889: O125 = "C"
L2890: P125 = "C"
L2891: Q125 = "C"
L2892: R125 = "C"
L2893: S125 = "C"
L2894: T125 = "C"
L2895: U125 = "Up to 2 decimal places, Arabic numerals (EX: 123456)\nMaximum 14 characters"
L2896: V125 = "Not Required"
L2897: W125 = "Not Required"
L2898: Y125 = "-"
L2899: Z125 = "-"
L2900: AA125 = "-"
L2901: AB125 = "SAR"
L2902: A126 = "Reason for invoice line charge "
L2903: B126 = "The reason of Invoice line level charge."
L2904: C126 = "NA"
L2905: D126 = "Line items - Charge at line level"
L2906: E126 = "BG-28"
L2907: F126 = "BT-144"
L2908: H126 = "cac:InvoiceLine / cac:AllowanceCharge / cbc:AllowanceChargeReason\n\n\nWith cbc:ChargeIndicator=\"true\""
L2909: I126 = "0..1\n"
L2910: J126 = "Text"
L2911: M126 = "BR-KSA-22\nBR-KSA-F-06"
L2912: O126 = "C"
L2913: P126 = "C"
L2914: Q126 = "C"
L2915: R126 = "C"
L2916: S126 = "C"
L2917: T126 = "C"
L2918: V126 = "Not Required"
L2919: W126 = "Not Required"
L2920: Y126 = 0
L2921: Z126 = 0
L2922: AA126 = "1,000 characters"
L2923: AB126 = "Cleaning"
L2924: A127 = "Code for the reason for invoice line charge "
L2925: B127 = "A Reason code corresponding to the 'reason' of line level charge.\n"
L2926: C127 = "NA"
L2927: D127 = "Line items - Charge at line level"
L2928: E127 = "BG-28"
L2929: F127 = "BT-145"
L2930: H127 = "cac:InvoiceLine / cac:AllowanceCharge / cbc:AllowanceChargeReasonCode\n\n\nWith cbc:ChargeIndicator=\"true\""
L2931: I127 = "0..1\n"
L2932: J127 = "Code"
L2933: M127 = "BR-KSA-20\nBR-KSA-CL-06"
L2934: O127 = "C"
L2935: P127 = "C"
L2936: Q127 = "C"
L2937: R127 = "C"
L2938: S127 = "C"
L2939: T127 = "C"
L2940: U127 = "Use the list of codes UNTDID 7161. The code for reason for an itemlevel Charge and the reason for item-level Charge must refer to the same reason for the Charge."
L2941: V127 = "Not Required"
L2942: W127 = "Not Required"
L2943: Y127 = "-"
L2944: Z127 = "-"
L2945: AA127 = "-"
L2946: AB127 = "CG"
L2947: A128 = "VAT line amount"
L2948: B128 = "VAT amount  as per Article 53"
L2949: C128 = "7.10 VAT amount as per Article 53(5)(j) of the VAT Implementing Regulation OR\n7.10 VAT amount as per Article 53(8)(e) of the VAT Implementing Regulation"
L2950: D128 = "Line items - Line VAT amount"
L2951: E128 = " -"
L2952: F128 = "KSA-11"
L2953: H128 = "cac:InvoiceLine / cac:TaxTotal / cbc:TaxAmount"
L2954: I128 = "1..1 if its parent context exists"
L2955: J128 = "Amount"
L2956: M128 = "BR-KSA-DEC-03\nBR-KSA-F-04\nBR-KSA-52\nBR-KSA-82"
L2957: O128 = "M"
L2958: P128 = "M"
L2959: Q128 = "M"
L2960: R128 = "O"
L2961: S128 = "O"
L2962: T128 = "O"
L2963: U128 = "Upto 2 decimal places, in SAR, in Arabic numerals (EX: 123456) "
L2964: V128 = "Required"
L2965: W128 = "Not Required"
L2966: Y128 = "-"
L2967: Z128 = "-"
L2968: AA128 = "-"
L2969: AB128 = "20.04"
L2970: A129 = "Currency for VAT line amount"
L2971: B129 = "Currency for VAT line amount"
L2972: C129 = "7.10 VAT amount as per Article 53(5)(j) of the VAT Implementing Regulation OR\n7.10 VAT amount as per Article 53(8)(e) of the VAT Implementing Regulation"
L2973: D129 = "Line items - Line VAT amount"
L2974: E129 = " -"
L2975: F129 = "BT-5"
L2976: H129 = "cac:InvoiceLine / cac:TaxTotal / cbc:TaxAmount @currencyID"
L2977: I129 = "1..1 if its parent context exists"
L2978: J129 = "Code"
L2979: M129 = "BR-KSA-CL-01\nBR-KSA-CL-02"
L2980: O129 = "M"
L2981: P129 = "M"
L2982: Q129 = "M"
L2983: R129 = "O"
L2984: S129 = "O"
L2985: T129 = "O"
L2986: V129 = "Required"
L2987: W129 = "Not Required"
L2988: Y129 = "-"
L2989: Z129 = "-"
L2990: AA129 = "-"
L2991: AB129 = "SAR"
L2992: A130 = "Line amount inclusive VAT"
L2993: B130 = "Line amount inclusive VAT"
L2994: C130 = "7.11 Subtotal (inclusive of VAT) OR \n7.11 Subtotal (inclusive of VAT) as per Article 53(8)(d) of the VAT Implementing Regulation with a statement saying “inclusive of
L2995: VAT”"
L2996: D130 = "Line items - Line amount with VAT"
L2997: E130 = " -"
L2998: F130 = "KSA-12"
L2999: H130 = "cac:InvoiceLine / cac:TaxTotal / cbc:RoundingAmount"
L3000: I130 = "0..1"
L3001: J130 = "Amount"
L3002: M130 = "BR-KSA-DEC-04\nBR-KSA-F-04\nBR-KSA-51\nBR-KSA-53\nBR-KSA-82"
L3003: O130 = "M"
L3004: P130 = "M"
L3005: Q130 = "M"
L3006: R130 = "M"
L3007: S130 = "M"
L3008: T130 = "M"
L3009: U130 = "Upto 2 decimal places, in SAR, in Arabic numerals (EX: 123456) "
L3010: V130 = "Required"
L3011: W130 = "Required with a statement saying “inclusive of VAT”"
L3012: Y130 = "-"
L3013: Z130 = "-"
L3014: AA130 = "-"
L3015: AB130 = "20.04"
L3016: A131 = "Currency for line amount inclusive VAT"
L3017: B131 = "Currency for line amount inclusive VAT"
L3018: C131 = "7.11 Subtotal (inclusive of VAT) OR \n7.11 Subtotal (inclusive of VAT) as per Article 53(8)(d) of the VAT Implementing Regulation with a statement saying “inclusive of
L3019: VAT”"
L3020: D131 = "Line items - Line amount with VAT"
L3021: E131 = " -"
L3022: F131 = "BT-5"
L3023: H131 = "cac:InvoiceLine / cac:TaxTotal / cbc:RoundingAmount @curencyID"
L3024: I131 = "1..1 if its parent context exists"
L3025: J131 = "Code"
L3026: M131 = "BR-KSA-CL-01\nBR-KSA-CL-02"
L3027: O131 = "M"
L3028: P131 = "M"
L3029: Q131 = "M"
L3030: R131 = "M"
L3031: S131 = "M"
L3032: T131 = "M"
L3033: V131 = "Required"
L3034: W131 = "Required"
L3035: Y131 = "-"
L3036: Z131 = "-"
L3037: AA131 = "-"
L3038: AB131 = "SAR"
L3039: A132 = "Prepayment VAT Category Taxable Amount"
L3040: B132 = "The sum total of VAT category taxable amount (BT-116) subject to specific VAT Category code of the associated Prepayment invoice(s)."
L3041: C132 = "7.13 prepayment subtotal (Exclusive of VAT) per Rate or exemption"
L3042: D132 = "Line items - Prepayment amount"
L3043: E132 = "-"
L3044: F132 = "KSA-31"
L3045: H132 = "cac:InvoiceLine / cac:TaxTotal / cac:TaxSubtotal / cbc:TaxableAmount"
L3046: I132 = "1..1 if its parent context exists"
L3047: J132 = "Amount"
L3048: L132 = "_"
L3049: M132 = "BR-KSA-75\nBR-KSA-79\nBR-KSA-80\nBR-KSA-DEC-06\nBR-KSA-F-04\n"
L3050: O132 = "C"
L3051: P132 = "C"
L3052: Q132 = "C"
L3053: R132 = "C"
L3054: S132 = "C"
L3055: T132 = "C"
L3056: U132 = "Up to 2 decimal places, Arabic numerals (EX: 123456)\nMaximum 14 characters"
L3057: V132 = "Required, if populated"
L3058: W132 = "Required, if populated"
L3059: Y132 = "-"
L3060: Z132 = "-"
L3061: AA132 = "-"
L3062: AB132 = "1000"
L3063: A133 = "Currency for Prepayment VAT category Taxable Amount"
L3064: B133 = "Currency for Prepayment VAT Category Taxable Amount "
L3065: C133 = "7.13 prepayment subtotal (Exclusive of VAT) per Rate or exemption"
L3066: D133 = "Line items - Prepayment amount"
L3067: E133 = "-"
L3068: F133 = "BT-5"
L3069: H133 = "cac:InvoiceLine / cac:TaxTotal / cac:TaxSubtotal / cbc:TaxableAmount @currencyID"
L3070: I133 = "1..1 if its parent context exists"
L3071: J133 = "Code"
L3072: L133 = "BR-CL-03"
L3073: M133 = "BR-KSA-CL-01\nBR-KSA-CL-02"
L3074: O133 = "C"
L3075: P133 = "C"
L3076: Q133 = "C"
L3077: R133 = "C"
L3078: S133 = "C"
L3079: T133 = "C"
L3080: V133 = "Required, if populated"
L3081: W133 = "Required, if populated"
L3082: Y133 = "-"
L3083: Z133 = "-"
L3084: AA133 = "-"
L3085: AB133 = "SAR"
L3086: A134 = "Prepayment VAT Category Tax Amount "
L3087: B134 = "The sum total of VAT category tax amount (BT-117) subject to specific VAT Category code of the associated Prepayment invoice(s)."
L3088: C134 = "7.14 prepayment VAT amount per Rate or exemption”"
L3089: D134 = "Line items - Prepayment amount"
L3090: E134 = "-"
L3091: F134 = "KSA-32"
L3092: H134 = "cac:InvoiceLine / cac:TaxTotal / cac:TaxSubtotal / cbc:TaxAmount"
L3093: I134 = "1..1 if its parent context exists"
L3094: J134 = "Amount"
L3095: L134 = "_"
L3096: M134 = "BR-KSA-75\nBR-KSA-79\nBR-KSA-80\nBR-KSA-DEC-06\nBR-KSA-F-04"
L3097: O134 = "C"
L3098: P134 = "C"
L3099: Q134 = "C"
L3100: R134 = "C"
L3101: S134 = "C"
L3102: T134 = "C"
L3103: U134 = "Upto 2 decimal places, in SAR, in Arabic numerals (EX: 123456) "
L3104: V134 = "Required, if populated"
L3105: W134 = "Required, if populated"
L3106: Y134 = "-"
L3107: Z134 = "-"
L3108: AA134 = "-"
L3109: AB134 = "150"
L3110: A135 = "Currency for Prepayment VAT Category Tax Amount "
L3111: B135 = "Currency for Prepayment VAT Category Tax Amount "
L3112: C135 = "7.14 prepayment VAT amount per Rate or exemption”"
L3113: D135 = "Line items - Prepayment amount"
L3114: E135 = "-"
L3115: F135 = "BT-5"
L3116: H135 = "cac:InvoiceLine / cac:TaxTotal / cac:TaxSubtotal / cbc:TaxAmount @currencyID"
L3117: I135 = "1..1 if its parent context exists"
L3118: J135 = "Code"
L3119: L135 = "BR-CL-03"
L3120: M135 = "BR-KSA-CL-01\nBR-KSA-CL-02"
L3121: O135 = "C"
L3122: P135 = "C"
L3123: Q135 = "C"
L3124: R135 = "C"
L3125: S135 = "C"
L3126: T135 = "C"
L3127: V135 = "Required, if populated"
L3128: W135 = "Required, if populated"
L3129: Y135 = "-"
L3130: Z135 = "-"
L3131: AA135 = "-"
L3132: AB135 = "SAR"
L3133: A136 = "Item name"
L3134: B136 = "The description of goods or services as per Article 53 of the VAT Implementing Regulation."
L3135: C136 = "7.1 Goods or Service Description as per Article 53(5)(f) of the VAT Implementing Regulation  OR\n7.1 Goods or Service Description as per Article 53(8)(c) of the VAT
L3136: Implementing Regulation"
L3137: D136 = "Line items - Description"
L3138: E136 = "BG-31"
L3139: F136 = "BT-153"
L3140: H136 = "cac:InvoiceLine / cac:Item / cbc:Name"
L3141: I136 = "1..1 if its parent context exists"
L3142: J136 = "Text"
L3143: L136 = "BR-25"
L3144: M136 = "BR-KSA-F-06"
L3145: O136 = "M"
L3146: P136 = "M"
L3147: Q136 = "M"
L3148: R136 = "M"
L3149: S136 = "M"
L3150: T136 = "M"
L3151: V136 = "Required"
L3152: W136 = "Required"
L3153: Y136 = "1 character"
L3154: Z136 = "1 character"
L3155: AA136 = "1,000 characters"
L3156: AB136 = "Item name"
L3157: A137 = "Item Buyer's identifier"
L3158: B137 = "An identifier, assigned by the Buyer, for the item."
L3159: C137 = "7.2 Goods or Service Code"
L3160: D137 = "Line items - Identifiers"
L3161: E137 = "BG-31"
L3162: F137 = "BT-156"
L3163: H137 = "cac:InvoiceLine /  cac:Item / cac:BuyersItemIdentification / cbc:ID"
L3164: I137 = "1..1 if its parent context exists"
L3165: J137 = "Identifier"
L3166: M137 = "BR-KSA-F-06"
L3167: O137 = "O"
L3168: P137 = "O"
L3169: Q137 = "O"
L3170: R137 = "O"
L3171: S137 = "O"
L3172: T137 = "O"
L3173: V137 = "Not Required"
L3174: W137 = "Not Required"
L3175: Y137 = "0 characters"
L3176: Z137 = "0 characters"
L3177: AA137 = "127 characters"
L3178: AB137 = "1234567"
L3179: A138 = "Item Seller's identifier"
L3180: B138 = "An identifier, assigned by the Seller, for the item."
L3181: C138 = "7.2 Goods or Service Code"
L3182: D138 = "Line items - Identifiers"
L3183: E138 = "BG-31"
L3184: F138 = "BT-155"
L3185: H138 = "cac:InvoiceLine /  cac:Item / cac:SellersItemIdentification / cbc:ID"
L3186: I138 = "1..1 if its parent context exists"
L3187: J138 = "Identifier"
L3188: M138 = "BR-KSA-F-06"
L3189: O138 = "O"
L3190: P138 = "O"
L3191: Q138 = "O"
L3192: R138 = "O"
L3193: S138 = "O"
L3194: T138 = "O"
L3195: V138 = "Not Required"
L3196: W138 = "Not Required"
L3197: Y138 = "0 characters"
L3198: Z138 = "0 characters"
L3199: AA138 = "127 characters"
L3200: AB138 = "123456"
L3201: A139 = "Item standard identifier"
L3202: B139 = "An item identifier based on a registered scheme.\n\nThis should include the product code type and the actual code. This list includes UPC (11 digit, 12 digit, 13 digit
L3203: EAN), GTIN (14 digit), Customs HS Code and multiple other codes"
L3204: C139 = "7.2 Goods or Service Code"
L3205: D139 = "Line items - Identifiers"
L3206: E139 = "BG-31"
L3207: F139 = "BT-157"
L3208: H139 = "cac:InvoiceLine /  cac:Item / cac:StandardItemIdentification / cbc:ID"
L3209: I139 = "1..1 if its parent context exists"
L3210: J139 = "Identifier"
L3211: M139 = "BR-KSA-F-06"
L3212: O139 = "O"
L3213: P139 = "O"
L3214: Q139 = "O"
L3215: R139 = "O"
L3216: S139 = "O"
L3217: T139 = "O"
L3218: V139 = "Not Required"
L3219: W139 = "Not Required"
L3220: Y139 = "0 characters"
L3221: Z139 = "0 characters"
L3222: AA139 = "127 characters"
L3223: AB139 = "1234567891234"
L3224: A140 = "Item net price"
L3225: B140 = "The price of an item, exclusive of VAT, after subtracting item price discount.\nThe Item net price has to be equal with the Item gross price minus the Item price discount."
L3226: C140 = "7.3 Unit Price as per Article 53(5)(h) of the VAT Implementing Regulation"
L3227: D140 = "Line items - Item price"
L3228: E140 = "BG-29"
L3229: F140 = "BT-146"
L3230: H140 = "cac:InvoiceLine / cac:Price / cbc:PriceAmount"
L3231: I140 = "1..1"
L3232: J140 = "Amount"
L3233: L140 = "BR-26"
L3234: M140 = "BR-KSA-EN16931-07\nBR-KSA-F-04\nBR-KSA-82"
L3235: O140 = "M"
L3236: P140 = "M"
L3237: Q140 = "M"
L3238: R140 = "M"
L3239: S140 = "M"
L3240: T140 = "M"
L3241: U140 = "Arabic numerals (EX: 123456)\nMaximum 14 characters"
L3242: V140 = "Required"
L3243: W140 = "Required"
L3244: Y140 = "-"
L3245: Z140 = "-"
L3246: AA140 = "-"
L3247: AB140 = "50.24"
L3248: A141 = "Currency for item net price"
L3249: B141 = "Currency for item net price"
L3250: C141 = "7.3 Unit Price as per Article 53(5)(h) of the VAT Implementing Regulation"
L3251: D141 = "Line items - Item price"
L3252: E141 = "BG-29"
L3253: F141 = "BT-5"
L3254: H141 = "cac:InvoiceLine / cac:Price / cbc:PriceAmount @ currencyID"
L3255: I141 = "1..1"
L3256: J141 = "Code"
L3257: L141 = "BR-CL-03"
L3258: M141 = "BR-KSA-CL-02"
L3259: O141 = "M"
L3260: P141 = "M"
L3261: Q141 = "M"
L3262: R141 = "M"
L3263: S141 = "M"
L3264: T141 = "M"
L3265: V141 = "Required"
L3266: W141 = "Required"
L3267: Y141 = "-"
L3268: Z141 = "-"
L3269: AA141 = "-"
L3270: AB141 = "SAR"
L3271: A142 = "Invoiced item VAT category code"
L3272: B142 = "The VAT category code for the invoiced item."
L3273: C142 = "7.9 VAT category code"
L3274: D142 = "Line items - VAT"
L3275: E142 = "BG-30"
L3276: F142 = "BT-151"
L3277: H142 = "cac:InvoiceLine / cac:Item / cac:ClassifiedTaxCategory / cbc:ID"
L3278: I142 = "1..1"
L3279: J142 = "Code"
L3280: L142 = "BR-CO-04\nBR-CL-18"
L3281: M142 = "BR-KSA-18"
L3282: O142 = "M"
L3283: P142 = "M"
L3284: Q142 = "M"
L3285: R142 = "M"
L3286: S142 = "M"
L3287: T142 = "M"
L3288: U142 = "Subset of UNCL5305 as specified in 11.2.4 of the XML implementation standards "
L3289: V142 = "Not Required"
L3290: W142 = "Not Required"
L3291: Y142 = "-"
L3292: Z142 = "-"
L3293: AA142 = "-"
L3294: AB142 = "S"
L3295: A143 = "Invoiced item VAT rate"
L3296: B143 = "The VAT rate, represented as percentage that applies to the invoiced item as per Article 53 of the VAT Implementing Regulation\n"
L3297: C143 = "7.8 VAT rate as per Article 53(5)(i) of the VAT Implementing Regulation"
L3298: D143 = "Line items - VAT"
L3299: E143 = "BG-30"
L3300: F143 = "BT-152"
L3301: H143 = "cac:InvoiceLine / cac:Item / cac:ClassifiedTaxCategory / cbc:Percent"
L3302: I143 = "1..1"
L3303: J143 = "Percentage"
L3304: L143 = "BR-Z-05\nBR-E-05"
L3305: M143 = "BR-KSA-11\nBR-KSA-DEC-02\nBR-KSA-F-04\n"
L3306: O143 = "M"
L3307: P143 = "M"
L3308: Q143 = "M"
L3309: R143 = "M"
L3310: S143 = "M"
L3311: T143 = "M"
L3312: U143 = "Upto 2 decimal places, in Arabic numerals (EX: 123456)\nValue between 0.00 and 100.00"
L3313: V143 = "Required"
L3314: W143 = "Not Required"
L3315: Y143 = "-"
L3316: Z143 = "-"
L3317: AA143 = "-"
L3318: AB143 = "20"
L3319: A144 = "Prepayment VAT Category Code"
L3320: B144 = "\nThe VAT category code (BT-118) of the associated Prepayment invoice(s)."
L3321: C144 = "NA"
L3322: D144 = "Line items - Prepayment amount"
L3323: E144 = "-"
L3324: F144 = "KSA-33"
L3325: H144 = "cac:InvoiceLine / cac:TaxTotal / cac:TaxSubtotal / cac:TaxCategory /  cbc:ID"
L3326: I144 = "1..1 if its parent context exists"
L3327: J144 = "Code"
L3328: L144 = "\nBR-CL-18"
L3329: M144 = "BR-KSA-75\nBR-KSA-18"
L3330: O144 = "C"
L3331: P144 = "C"
L3332: Q144 = "C"
L3333: R144 = "C"
L3334: S144 = "C"
L3335: T144 = "C"
L3336: V144 = "Not Required"
L3337: W144 = "Not Required"
L3338: Y144 = "-"
L3339: Z144 = "-"
L3340: AA144 = "-"
L3341: AB144 = "S"
L3342: A145 = "Prepayment VAT rate"
L3343: B145 = "\nThe VAT rate (BT-119) of the specific VAT category code of the associated Prepayment invoice(s)."
L3344: C145 = "7.15 prepayment VAT rate, per Rate or exemption"
L3345: D145 = "Line items - Prepayment amount"
L3346: E145 = "-"
L3347: F145 = "KSA-34"
L3348: H145 = "cac:InvoiceLine / cac:TaxTotal / cac:TaxSubtotal / cac:TaxCategory / cbc:Percent"
L3349: I145 = "1..1 if its parent context exists"
L3350: J145 = "Percentage"
L3351: L145 = "_"
L3352: M145 = "BR-KSA-75\nBR-KSA-76\nBR-KSA-77\nBR-KSA-78\nBR-KSA-DEC-02\n"
L3353: O145 = "C"
L3354: P145 = "C"
L3355: Q145 = "C"
L3356: R145 = "C"
L3357: S145 = "C"
L3358: T145 = "C"
L3359: U145 = "Upto 2 decimal places, in Arabic numerals (EX: 123456)\nValue between 0.00 and 100.00"
L3360: V145 = "Required, if populated"
L3361: W145 = "Required, if populated"
L3362: Y145 = "-"
L3363: Z145 = "-"
L3364: AA145 = "-"
L3365: AB145 = "15"
L3366: A146 = "Tax scheme ID"
L3367: B146 = "Mandatory element. Use “VAT”"
L3368: C146 = "NA"
L3369: D146 = "Line items - VAT"
L3370: E146 = "BG-30"
L3371: F146 = "KSA-21"
L3372: H146 = "cac:InvoiceLine / cac:Item / cac:ClassifiedTaxCategory / cac:TaxScheme / cbc:ID"
L3373: I146 = "1..1"
L3374: J146 = "string"
L3375: O146 = "M"
L3376: P146 = "M"
L3377: Q146 = "M"
L3378: R146 = "M"
L3379: S146 = "M"
L3380: T146 = "M"
L3381: V146 = "Not Required"
L3382: W146 = "Not Required"
L3383: Y146 = "-"
L3384: Z146 = "-"
L3385: AA146 = "-"
L3386: AB146 = "VAT"
L3387: A147 = "\t\nItem price base quantity"
L3388: B147 = "     \nThe number of item units to which the price applies."
L3389: C147 = "7.4 Quantity as per Article 53 of the VAT Implementing Regulation"
L3390: D147 = "Line items - Item price"
L3391: E147 = "BG-29"
L3392: F147 = "BT-149"
L3393: H147 = "cac:InvoiceLine / cac:Price / cbc:BaseQuantity"
L3394: I147 = "0..1"
L3395: J147 = "Quantity"
L3396: M147 = "BR-KSA-F-04"
L3397: O147 = "O"
L3398: P147 = "O"
L3399: Q147 = "O"
L3400: R147 = "O"
L3401: S147 = "O"
L3402: T147 = "O"
L3403: U147 = "In Arabic numerals (The following numerals: 1234567890)"
L3404: V147 = "Not Required"
L3405: W147 = "Not Required"
L3406: Y147 = "-"
L3407: Z147 = "-"
L3408: AA147 = "-"
L3409: AB147 = "1"
L3410: A148 = "Item price base quantity unit code"
L3411: B148 = "Item price base quantity unit code"
L3412: C148 = "7.4 Quantity as per Article 53 of the VAT Implementing Regulation"
L3413: D148 = "Line items - Item price"
L3414: E148 = "BG-29"
L3415: F148 = "BT-150"
L3416: H148 = "cac:InvoiceLine / cac:Price / cbc:BaseQuantity @unitCode"
L3417: I148 = "0..1"
L3418: J148 = "Code"
L3419: M148 = "BR-KSA-F-06"
L3420: O148 = "O"
L3421: P148 = "O"
L3422: Q148 = "O"
L3423: R148 = "O"
L3424: S148 = "O"
L3425: T148 = "O"
L3426: V148 = "Not Required"
L3427: W148 = "Not Required"
L3428: Y148 = "0 characters"
L3429: Z148 = "0 characters"
L3430: AA148 = "127 characters"
L3431: AB148 = "PCE"
L3432: A149 = "Price allowance indicator"
L3433: B149 = "An indicator that this AllowanceCharge describes a discount/Charge. The value of this tag indicating discount (Allowance) must be \"false\"."
L3434: C149 = "NA"
L3435: D149 = "Line items - Item price"
L3436: E149 = "BG-29"
L3437: F149 = " -"
L3438: H149 = "cac:InvoiceLine / cac:Price /  cac:AllowanceCharge / cbc:ChargeIdicator"
L3439: I149 = "1..1 if its parent context exists"
L3440: J149 = "Boolean"
L3441: M149 = "BR-KSA-EN16931-06"
L3442: O149 = "C"
L3443: P149 = "C"
L3444: Q149 = "C"
L3445: R149 = "C"
L3446: S149 = "C"
L3447: T149 = "C"
L3448: V149 = "Not Required"
L3449: W149 = "Not Required"
L3450: Y149 = "-"
L3451: Z149 = "-"
L3452: AA149 = "-"
L3453: AB149 = "Fixed value \"false\""
L3454: A150 = "Item price discount"
L3455: B150 = "The total discount subtracted from the Item gross price to calculate the Item net price.        \nOnly applies if the discount is provided per unit and if it is not
L3456: included in the Item gross price.\nThis is in the context of the line item price level (not the line item level)."
L3457: C150 = "7.6 Discount or rebate amount, if discount is provided at line item level as per Article 53(5)(h) of the VAT Implementing Regulation"
L3458: D150 = "Line items - Item price"
L3459: E150 = "BG-29"
L3460: F150 = "BT-147"
L3461: H150 = "cac:InvoiceLine / cac:Price /  cac:AllowanceCharge / cbc:Amount"
L3462: I150 = "1..1 if its parent context exists"
L3463: J150 = "Amount"
L3464: M150 = "BR-KSA-F-04"
L3465: O150 = "C"
L3466: P150 = "C"
L3467: Q150 = "C"
L3468: R150 = "C"
L3469: S150 = "C"
L3470: T150 = "C"
L3471: U150 = "In Arabic numerals (The following numerals: 1234567890)"
L3472: V150 = "Not Required"
L3473: W150 = "Not Required"
L3474: Y150 = "-"
L3475: Z150 = "-"
L3476: AA150 = "-"
L3477: AB150 = "10"
L3478: A151 = "Currency for item price discount"
L3479: B151 = "Currency for item price discount"
L3480: C151 = "7.6 Discount or rebate amount, if discount is provided at line item level as per Article 53(5)(h) of the VAT Implementing Regulation"
L3481: D151 = "Line items - Item price"
L3482: E151 = "BG-29"
L3483: F151 = "BT-5"
L3484: H151 = " cac:InvoiceLine / cac:Price /  cac:AllowanceCharge / cbc:Amount @ currencyID"
L3485: I151 = "1..1 if its parent context exists"
L3486: J151 = "Code"
L3487: L151 = "BR-CL-03"
L3488: M151 = "BR-KSA-CL-02"
L3489: O151 = "C"
L3490: P151 = "C"
L3491: Q151 = "C"
L3492: R151 = "C"
L3493: S151 = "C"
L3494: T151 = "C"
L3495: V151 = "Not Required"
L3496: W151 = "Not Required"
L3497: Y151 = "-"
L3498: Z151 = "-"
L3499: AA151 = "-"
L3500: AB151 = "SAR"
L3501: A152 = "Item gross price"
L3502: B152 = "The unit price, exclusive of VAT, before subtracting Item price discount."
L3503: C152 = "7.3 Unit Price as per Article 53 of the VAT Implementing Regulation"
L3504: D152 = "Line items - Item price"
L3505: E152 = "BG-29"
L3506: F152 = "BT-148"
L3507: H152 = "cac:InvoiceLine / cac:Price /  cac:AllowanceCharge / cbc:BaseAmount"
L3508: I152 = "1..1 if its parent context exists"
L3509: J152 = "Amount"
L3510: M152 = "BR-KSA-F-04"
L3511: O152 = "C"
L3512: P152 = "C"
L3513: Q152 = "C"
L3514: R152 = "C"
L3515: S152 = "C"
L3516: T152 = "C"
L3517: U152 = "In Arabic numerals (The following numerals: 1234567890)"
L3518: V152 = "Not Required"
L3519: W152 = "Not Required"
L3520: Y152 = "-"
L3521: Z152 = "-"
L3522: AA152 = "-"
L3523: AB152 = "60.25"
L3524: A153 = "Currency for item gross prices"
L3525: B153 = "Currency for item gross prices. This is in the context of the line item price level (not the line item level)."
L3526: C153 = "7.3 Unit Price as per Article 53 of the VAT Implementing Regulation"
L3527: D153 = "Line items - Item price"
L3528: E153 = "BG-29"
L3529: F153 = "BT-5"
L3530: H153 = "cac:InvoiceLine / cac:Price /  cac:AllowanceCharge / cbc:BaseAmount @ currencyID"
L3531: I153 = "1..1 if its parent context exists"
L3532: J153 = "Code"
L3533: L153 = "BR-CL-03"
L3534: M153 = "BR-KSA-CL-02"
L3535: O153 = "C"
L3536: P153 = "C"
L3537: Q153 = "C"
L3538: R153 = "C"
L3539: S153 = "C"
L3540: T153 = "C"
L3541: V153 = "Not Required"
L3542: W153 = "Not Required"
L3543: Y153 = "-"
L3544: Z153 = "-"
L3545: AA153 = "-"
L3546: AB153 = "SAR"
L3547: Merged cells: A1:A3 B1:B3 C1:C3 D1:D3 E1:F2 G1:G2 H1:J2 L1:M1 L2:L3 M2:M3 O1:U1 O2:T2 U2:U3 V1:V3 W1:W3 Y1:AA2 AB1:AB3
```

### Page 3

```text
L1: Worksheet: Stamp example
L2: Dimensions: 1 rows x 1 columns; state=visible
L3: All nonempty stored cells follow; omitted coordinates within these dimensions are blank. Formula text is not recalculated.
```

