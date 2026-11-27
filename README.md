# Documented identifier claim audit

An offline static audit compares documentation claims with Python call evidence.

```
ark-validation-claim-audit audit [repo] [--json] [--verbose] [--fail-on high|medium] [--ignore PREFIX]
python3 -m ark_validation_claim_audit audit [repo]
```

The default threshold is high; medium includes test-only evidence. Ignore accepts a repeatable path prefix. Source is parsed without execution.

```
documented-ark-validation-claim-false
documented-no-ark-validation-claim-false
```

The first finding marks unsupported affirmative claims; the second marks negative claims contradicted by production evidence.

## Matched phrases

```
validate ark
validates ark
validating ark
ark validation
ark validations
ark validator
ark validation check
ark check
check ark
verify ark
ark verification
ark is valid
ark is invalid
valid ark
invalid ark
ark validity
ark format validation
validate ark format
ark length validation
ark character validation
is valid ark
is ark valid
ark validation library
ark validation function
ark validation tool
checks ark
checking ark
verifies ark
verifying ark
validate archival resource key
validates archival resource key
validating archival resource key
archival resource key validation
archival resource key validations
archival resource key validator
archival resource key validation check
archival resource key check
check archival resource key
verify archival resource key
archival resource key verification
archival resource key is valid
archival resource key is invalid
valid archival resource key
invalid archival resource key
archival resource key validity
archival resource key format validation
validate archival resource key format
is valid archival resource key
is archival resource key valid
archival resource key validation library
no ark validation
does not validate ark
no ark validator
no ark validation check
does not support ark validation
without ark validation
ark validation not supported
ark validation not available
cannot validate ark
cannot check ark
does not check ark
no ark check
does not verify ark
no ark verification
ark validation not implemented
does not validate ark format
no archival resource key validation
does not validate archival resource key
no archival resource key validator
archival resource key validation not supported
cannot validate archival resource key
does not verify archival resource key
no archival resource key verification
archival resource key validation not implemented
```

```
ark
archival resource key
archival resource
n2t.net
identifier
digits
prefix
suffix
```

## Limitations

A normalisation call returns the input unchanged and never judges it.

A conversion call returns an empty string and never judges a string.

A network fetch asks a service for a record and never judges a string.

A direct pattern match is a shape check, not a library judgement.

A Handle call judges a wider namespace and is not recognised.

A DOI call judges a digital object identifier string and is not recognised.

An arXiv call judges a preprint identifier string and is not recognised.

A PMID call judges a bare integer string and is not recognised.

The validators package does not provide the relevant route.

The stdnum package does not provide the relevant route.

Strings, comments, imports and bare references do not establish a call.

Syntax errors prevent source evidence.

Calls split across modules do not combine into evidence.

A subprocess invocation does not count.

Roadmap, changelog and TODO prose can produce claims without implemented code.

The library does not establish registration of any string.

There is a check character, and neither library route checks it.

A mistyped check character still passes the shape check.

Uppercase letters pass: ark:/13030/TF5P30086K is accepted.

A trailing space passes the shape check.

A trailing newline passes the shape check.

An embedded newline fails the shape check.

A leading space fails the shape check.

A resolver form is accepted: http://n2t.net/ark:/13030/tf5p30086k is accepted.

A secure resolver form fails: https://n2t.net/ark:/13030/tf5p30086k is rejected.

An empty string fails the shape check.

A single-character slip in the body still passes the shape check.

A parsing call raises an error on invalid input instead of judging it.

Non-string input raises an error instead of judging.

A one-digit authority number passes: ark:/0/x is accepted.

The last characters need not be digits: ark:/13030/tf5p30086k ends in a letter and is accepted.

The canonical alphabet excludes vowels and the letter l, but the name part still accepts them.

A bare resolver prefix is accepted: ark:13030/tf5p30086k is accepted.

A name with extra segments passes the shape check.

A signed authority number passes parsing: ark:/+13030/x parses.

A trailing slash passes: ark:/13030/tf5p30086k/ is accepted.

An empty name passes parsing: ark:/13030/ parses.

```
validate ark
```

The bare phrase above can describe a manual runbook step.

```
ark validation
```

The bare phrase above can describe a roadmap feature.

```
ark validator
```

The bare phrase above can describe a hosted web page.

```
ark check
```

The bare phrase above can describe a field-presence lint rule.

```
check ark
```

The bare phrase above can describe a manual runbook step.

```
verify ark
```

The bare phrase above can describe a visual account confirmation.

```
ark validation check
```

The bare phrase above can describe a field-presence check.

```
valid ark
```

The bare phrase above can appear as example output.

```
ark is valid
```

The bare phrase above can appear as example error text.

```
ark is invalid
```

The bare phrase above can name a configuration flag or column.

```
ark validity
```

The bare phrase above can describe a format without code.

```
ark format validation
```

The bare phrase above can describe a shape-only check.

```
validate ark format
```

The bare phrase above can name a specification section.

```
validate archival resource key
```

The bare phrase above can describe a manual runbook step.

```
archival resource key validation
```

The bare phrase above can describe a manual runbook step.

```
check archival resource key
```

The bare phrase above can describe a manual runbook step.

```
verify archival resource key
```

The bare phrase above can name a specification section.

```
archival resource key check
```

The bare phrase above can name a reference-data checklist item.

```
archival resource key validation check
```

The bare phrase above can describe a result from an external platform.

```
archival resource key validator
```

The bare phrase above alone names a string without judging it.

```
ark
```

The bare phrase above alone does not claim a judgement.

```
archival resource key
```

The bare phrase above alone does not claim a judgement.

```
archival resource
```

The bare phrase above alone does not claim a judgement.

```
n2t.net
```

The bare phrase above alone does not claim a judgement.

```
identifier
```

The bare phrase above alone does not claim a judgement.

```
digits
```

The bare phrase above alone does not claim a judgement.

```
prefix
```

The bare phrase above alone does not claim a judgement.

```
suffix
```

The bare phrase above alone does not claim a judgement.

The generic callable `ark_checker` has no corresponding affirmative phrase.

The idutils predicate returns a match object or a Boolean value; the arklet form validator returns None or raises a validation error. These calls establish static evidence, not runtime correctness.

## Differentiation

fetching an ARK record over the network (the registry-lookup family).

reading an ARK out of text or a document (the extraction family).

computing the check character for an ARK (the checksum family).

minting a new ARK (the minting family).

resolving an ARK to its object (the resolution family).

checking whether a shoulder string is well-formed (the shoulder family).

checking whether a string is a well-formed research organization registry identifier string (the ror family).

checking whether a string is a well-formed digital object identifier string (the doi family).

checking whether a string is a well-formed handle-system string (the handle family).

checking whether a string is a well-formed uniform resource name (the urn family).

checking whether a string is a well-formed preprint identifier string (the arxiv family).

checking whether a string is a well-formed bare decimal integer string (the pmid family).

checking whether a string is a well-formed PubMed Central ID string (the pmcid family).

checking whether a string is a well-formed text-content string (the istc family).

checking whether a string is a well-formed science-resource string (the cstr family).

checking whether a string is a well-formed openalex string (the openalex family).

checking whether a string is a well-formed authority-file string (the viaf family).

checking whether a string is a well-formed wikidata string (the wikidata family).

checking whether a string is a well-formed authority record string (the gnd family).

checking whether a string is a well-formed archive string (the hal family).

checking whether a string is a well-formed software-heritage string (the swh family).

checking whether a string is a well-formed research-resource string (the rrid family).

checking whether a string is a well-formed six-letter classification string (the cfi family).

checking whether a creditor-reference string is well-formed (the creditor-reference family).

reading a classification string out of a document (the classification-code-extraction family).

looking a string up by its classification code (the classification-code-lookup family).

assigning a new classification code to a string (the classification-code-assignment family).

checking whether a GRID identifier string is well-formed (the grid family).

checking whether input is checked at all (the generic validation family).

checking whether a book number passes the ISBN-10 / ISBN-13 check digit (the ISBN-validation family).

checking whether a serial number passes the ISSN check digit (the ISSN-validation family).

checking whether a bank account number passes the IBAN check digit (the IBAN-validation family).

checking whether a universally unique identifier string is well-formed (the UUID-validation family).

checking whether a version string is a well-formed semantic version (the semver-validation family).

checking whether a hardware address string is well-formed (the MAC-address-validation family).

checking whether a business identifier code string is well-formed (the BIC-validation family).

checking whether a cron-expression string is well-formed (the cron-expression-validation family).

turning a cron-expression string into a human-readable sentence (the cron-expression-description family).

checking whether anything runs on a schedule (the scheduled-execution family).

checking whether a date string is well-formed (the date-validation family).

checking whether a call times out (the timeout family).

checking whether a payment is processed (the payment-processing family).

reading a card number out of a document (the credit-card-extraction family).

checking whether a user is authenticated (the auth family).

hashing a password (the password-hashing family).

generating a password (the password-generation family).

encrypting a PDF (the PDF-encryption family).

sending an email (the email-sending family).

sending a text message (the SMS-sending family).

reading data out of a document (the document-extraction family).

scanning a barcode (the barcode-scanning family).

checking whether an email address is well-formed (the email-validation family).

checking whether a phone number is well-formed (the phone-validation family).

checking whether a password is strong (the password-strength family).

checking whether a document matches a JSON Schema (the JSON-Schema-validation family).

checking whether a card number is well-formed (the credit-card-validation family).

checking whether a domain name is well-formed (the domain-validation family).

checking whether a URL is well-formed (the URL-validation family).

checking whether an IP address is well-formed (the IP-validation family).

parsing JSON (the JSON-parsing family).

matching a regular expression (the regex family).

parsing a URL (the URL-parsing family).

fetching a URL (the URL-fetching family).

resolving a domain name (the DNS family).

generating a barcode (the barcode-generation family).

reading an account number out of a document (the account-extraction family).

reading a vehicle identification number out of a document (the VIN-extraction family).

decoding a vehicle identification number (the VIN-decoding family).

looking up a vehicle identification number's history (the VIN-history-lookup family).

checking whether a hex color string is well-formed (the hex-color-validation family).

checking whether a researcher identifier string is well-formed (the ORCID-validation family).

checking whether a name identifier string is well-formed (the ISNI-validation family).

checking whether a chemical registry number string is well-formed (the CASRN-validation family).

checking whether a stock-exchange identifier string is well-formed (the SEDOL-validation family).

checking whether a securities identifier string is well-formed (the ISIN-validation family).

looking up a securities identifier's record (the ISIN-record-query family).

reading a securities identifier out of a document (the ISIN-extraction family).

checking whether a security identifier string is well-formed (the CUSIP-validation family — a CUSIP is a 9-character security identifier with a mod-10 check digit, and judging one says nothing about an ARK).

checking whether a device identifier string is well-formed (the IMEI-validation family).

checking whether a mobile equipment identifier string is well-formed (the MEID-validation family).

checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family).

checking whether a music number string is well-formed (the ISMN-validation family).

checking whether an audiovisual number string is well-formed (the ISAN-validation family).

checking whether a release identifier string is well-formed (the GRid-validation family).

checking whether a barcode number string is well-formed (the EAN-validation family).

checking whether a serial number string is well-formed (the generic-serial-number family).

checking whether a financial instrument identifier string is well-formed (the FIGI-validation family).

looking up a financial instrument identifier's record (the FIGI-record-query family).

reading a financial instrument identifier out of a document (the FIGI-extraction family).

checking whether a recording code string is well-formed (the ISRC-validation family).

checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family).

checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family).

checking whether a Tron address string is well-formed (the Tron-address-validation family).

checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family).

checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family).

checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family).

checking whether a transaction hash string is well-formed (the transaction-hash-validation family).

checking whether a private key string is well-formed (the private-key-validation family).

looking up a balance or transactions on a block explorer (the block-explorer family).

generating an address (the address-generation family).

reading an address out of a document (the address-extraction family).

confirming receipt of a payment (the payment-receipt family).

reading a spreadsheet (the spreadsheet-reading family).

generating a spreadsheet (the spreadsheet-generation family).

reading a Word document (the Word-reading family).

generating a Word document (the Word-generation family).

reading a presentation (the presentation-reading family).

generating a presentation (the presentation-generation family).

extracting text from a PDF (the PDF-extraction family).

generating a PDF (the PDF-generation family).

merging PDFs (the PDF-merging family).

splitting a PDF (the PDF-splitting family).

rotating a PDF (the PDF-rotation family).

filling a PDF form (the PDF-form-filling family).

watermarking a PDF (the PDF-watermarking family).

redacting a PDF (the PDF-redaction family).

compressing a PDF (the PDF-compression family).

annotating a PDF (the PDF-annotation family).

checking whether a container number string is well-formed (the container-number-validation family).

checking whether a library identifier string is well-formed (the ISIL-validation family).

checking whether a ship number string is well-formed (the IMO-validation family).

checking whether a subscriber identity string is well-formed (the IMSI-validation family).

checking whether a tax identifier string is well-formed (the VATIN-validation family).

checking whether a structured creditor reference string is well-formed (the creditor-reference-validation family).

checking whether a classification string is well-formed (the classification-validation family).

checking whether a six-character classification string is well-formed (the CFI-validation family).
