# Coursework evidence

Use these headings to organise your own results and explanations. Replace
bracketed prompts and remove unused prompts. Supplied headings are permitted
reuse; the evidence and explanation must be your own. Refer to short saved
logs rather than pasting entire CI logs.

Staff will not open your private GitHub repository. Save PR pages and CI
runs as PDFs or screenshots, with short log excerpts, in `evidence/` and
give their paths below alongside the URLs.

Complete and commit this file with your other documentation before the final
release checks. Record the final release hash, CI run and fresh-checkout outcome
in the separately submitted `SUBMISSION.txt`, outside the repository, and
submit the final CI run as a separate PDF or screenshot.

## 1. Starting point and Git review

- Starting commit:
   starting hash - 9f98ac3cf2872643656f2f89fa4dd8747ec369f2
   branch name - coursework
- Reused lab files, tests and examples: 
   My labwork (calculator-save2) - i have used my labwork as the baseline for my coursework, it has the four neccesery functions, test_calculator.py, CI workflow, and requirement-dev.txt
   SCCM4910 student pack - this includes batch runner.py, batch_calclator.py, data examples and the EVIDENCE.md template
   FILL OUT LATER - 
- Feature branch and PR: 
   branch name - coursework
   FILL OUT LATER -
- Self-review: [what you checked in the diff and the outcome]

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

- Requirement and retained test: 
   The requiremenets i selected was to implament the addition operation in process_calcualtion
   The retained test was -(test_add_returns_ok_with_sum
   The test expected the function to return:
   ("OK", 17, "")
   This means that when two numbers are added the, function should return the status "OK", the calculated answer 17, and an empty error code
   I kept this test in the final test suite to show that the missing function was identified and succesfully fixed by me

- Expected result and actual failure: [your explanation]
   The expected result was ("OK", 17, "")
   Before the fix, the function did not return the expected result because it was still an incmplet holder
   During local testing, the assurtion failed with:
   Assert None == ('OK', 17, '')
   This happed due to the function returning None and not the expected tuple
   The CI test also FAILED on the same requirement, that failure showed that the expected calculation result was not being returned
   The local and CI failures highliedted that the problem was in the implamnetation rather than being caused by only one testing enviroment

- Before/fix commits: [hashes]
   The comit hash BEFORE the fix:
   https://github.com/qpexy/calculator/actions/runs/48437895813/job/148781462289
   The comit hash AFTER the fix:
   https://github.com/qpexy/calculator/actions/runs/48613207672/job/149390898247
   Both these commit hashes show the full code BEFORE and AFTER implementing the missing function

- Failing/passing local runs: [commands, outcomes and saved log paths]
   I used the following command to run the test localy (on a VM machine);
   python3 -m pytest -v
   before the fix the test failed beacue the function returned none insted of the intened ("OK", 17, "")
   the other six lab tests passed
   After the fix i ran the same commanded stated above and all 7 tested passed
   the saved output was:
   evidence/local-after.txt

- Failing/passing CI runs: [URLs, matching commit hashes and saved files in evidence/]
   I also used Github action workflow for the addition test did not recive expected results
   CI run URL:
   https://github.com/qpexy/calculator/actions/runs/48437895813/job/148781462289
   after the fix i used Github workflow actions again to check if the implemetation worked correctly, the pass confurmnedt it was a success
   CI run URL:
   https://github.com/qpexy/calculator/actions/runs/48613207672/job/149390898247

- CI diagnosis: [event, runner, job, failed step and useful log message]






- Cause and implementation fix: [explain what changed and why]
   the original process_calculation function contained a raise NotImplemetedError placeholder this means that the calcuation functionallity has not been set up yet
   when the addition test called the function, it could not recive the expected results. This was a valid initial failure due to the test being designed to identify missing requirements
   i fix this problem by
   1. removing whitespace from the operation and number inputs using .strip()
   2. creating a dictonary containing the four operations
   3. checked whether the reques operation was valid and if it was not returning "UNKNOWN_OPERATION"
   4. converting the strings to floats
   5. cheching for division by "0" and returning "DIVISION_BY_ZERO"
   6. using the dictonary to inport the operations
   7. returning a successful result in the format ("OK", result, "")



## 3. Repeatable checks and local hook

- Common check script: [path and invocation used locally and in CI]
- Prerequisites and hook installation: [commands or README reference]
- Blocked commit attempt: [short transcript, base commit and working-tree state]
- Permitted commit after the fix: [short transcript and resulting hash]
- Hook limitations and independent CI checks: [your explanation]

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs: [commands and saved output/diagnostic paths]
- Container build/run commands and image tag: [README reference or commands]
- Input/output transfer: [how files enter and leave the container]
- Mixed-run interpretation: [summary, one error and later successful records]
- Python version and Docker environment: [what you used]

## 5. Container checks in CI during development

- Checked-out source commit and CI run: [hash, URL and saved file in evidence/]
- Test gate, image build and smoke-test outcomes: [steps and results]
- Smoke fixture and expected-output check: [paths and what is asserted]
- Failure handling: [why failed tests stop the build and wrong output fails CI]

## 6. Reproduction notes

- Checkout tested during development: [commit]
- Documented setup and commands tried: [README reference]
- Outcome and any limitations: [your results]

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
