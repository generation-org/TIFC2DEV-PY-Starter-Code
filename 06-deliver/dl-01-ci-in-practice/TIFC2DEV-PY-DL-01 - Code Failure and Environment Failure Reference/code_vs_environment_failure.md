Code Failure vs Environment Failure

Code failure

CI log example

AssertionError: assert 200 == 201

What it means

The test expects get_status_code() to return 201, but the function returns 200.

Does it fail locally?

Yes. The same test should fail on the learner's laptop because the disagreement is between the test and the application behaviour.

Typical fix

Correct the code or the assertion so the expected behaviour and actual behaviour match.

Environment failure

CI log example

ModuleNotFoundError: No module named 'flask_cors'

What it means

The application imports flask_cors, but flask-cors is missing from requirements.txt. CI creates a fresh environment and therefore cannot import the package.

Does it fail locally?

No, if flask-cors is already installed in the learner's local virtual environment.

Typical fix

Add the missing dependency to requirements.txt:

flask-cors

Then push the change and wait for CI to run again.

Diagnostic question

Does the test fail on my laptop too?

Yes: investigate the code or test.

No: investigate the CI environment, dependencies, or configuration.

