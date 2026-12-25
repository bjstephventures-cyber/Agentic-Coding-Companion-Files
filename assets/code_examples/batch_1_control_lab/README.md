# Git Control Lab

This disposable shell exercise verifies the Git sequence referenced in Chapters 3 and 6.

It creates a temporary directory, initializes a local repository, records a baseline commit, makes one intentional edit, confirms the diff, restores the file, and confirms the working tree is clean.

## Run

```bash
bash run_git_control_lab.sh
```

## Expected Result

```text
PASS: baseline, diff, restore, and clean-status checks completed
```

## Safety

- Uses synthetic text only.
- Uses no network access.
- Uses no credentials.
- Deletes only the temporary directory created by the script.
- Does not change any other repository.
