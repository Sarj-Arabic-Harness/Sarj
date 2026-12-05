# Restore the 500 matched hosted trials

The encrypted archive contains the 250 selected Sol trials and 250 selected Sonnet trials on the same cases as the GPU study. It preserves each selected attempt directory in full, including the original provider receipts, tool observations, native grading evidence, review templates, and generated artifacts. The encrypted inventory maps every selected run UUID to its public task ID and original path. Healthcare cases use the GPU study’s public aliases in that mapping.

Each model’s original experiment manifest, the standalone harness Python sources and the benchmark’s hosting adapter are under `provenance/` in the restored directory. These manifests describe the full 500-task configuration. Only the matched 250 completed attempts per model appear under `trials/`. The archive contains 7,117 original files totaling 1,493,904,941 bytes. Identical file contents occupy a single archive member.

## Restore and verify

Use Python 3.9 or newer and GnuPG 2.2 or newer. Obtain the **hosted archive passphrase file** privately from the study owner. The hosted archive and the GPU archive have separate keys. The restored evidence contains patient records, third-party source material and private trial state. Choose a private destination with at least 5 GB available.

Run this command from the `hosted-archive` directory. The parent directory of the destination must exist. The restore creates the destination after verification.

```sh
python3 restore.py \
  --passphrase-file /private/location/hosted-archive.passphrase \
  --destination /private/location/sarj-hosted-trials
```

The restore checks the size and SHA-256 of each encrypted part and of the combined ciphertext. It verifies OpenPGP integrity, the encrypted inventory and all original file hashes. For each trial it compares the original record and evaluation against the runner’s canonical checksums in `complete.json`. It checks that all 500 run IDs are distinct and that the same 250 public tasks occur once per model.

After restoration, `hosted-inventory.json` contains the original paths, byte counts, SHA-256 digests and executable flags. The public index lists only aggregate counts and ciphertext receipts. [Public index](index.json)

A local verification using GnuPG 2.5.18 restored all 7,117 files. An independent comparison matched every restored file’s SHA-256, byte length and executable flag to its original, and matched all 500 run IDs to the 250 paired GPU cases using the study’s healthcare aliases.

To verify the four-model export against the restored evidence, run the following from this directory. The verification covers 1,000 published trials and 500 hosted checkpoints.

```sh
python3 ../build_four_model.py --run-root /private/location/sarj-hosted-trials
```
