# Portable notebook

`pilot100.ipynb` installs the locked runner dependencies once and invokes the
same pilot CLI used outside notebooks. A model server is configured separately.
The notebook has no saved credentials, outputs, model results, or execution
counts. Model execution requires explicit configuration and enabling its run
cell. Missing source data stays visible instead of silently removing tasks.
