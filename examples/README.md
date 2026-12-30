# Running the examples

The files use example.com and fictional query counts. Run the commands from a new directory with Git and Python 3.9 or later.

## Windows

In PowerShell, check that `python --version` shows Python 3.9 or newer. Keep the quotes around the folder name.

```powershell
git clone https://github.com/Paul030508/google-search-seo.git "SEO examples"
Set-Location -LiteralPath 'SEO examples'
python .\tools\check_examples.py
```

## macOS and Linux

```sh
git clone https://github.com/Paul030508/google-search-seo.git "SEO examples"
cd "SEO examples"
python3 tools/check_examples.py
```

## Expected output

```text
PASS: all examples matched the expected results
```

The example runner exits with code 0 when the findings match the expected results. It makes changes only in a temporary directory.

To see the original indexing conflict, run the underlying audit in PowerShell.

```powershell
python .\skills\google-search-seo\scripts\seo_audit.py .\examples\site --base-url https://example.com/ --expect-indexable pricing/index.html --expect-noindex preview/index.html --summary
$LASTEXITCODE
```

Here, **1 is expected**. Both pages have `noindex`. The pricing page should be searchable and the preview should stay excluded. The test above removes the pricing tag from a temporary copy, checks that the preview still has its tag and verifies the click totals in [the two exports](traffic/).
