# SplitWitness

Copy the hidden .chainguard directory into a repository with CSV train and evaluation fixtures under dataset/. Set contract.json to the minimum evaluation count per subgroup. Run python3 .chainguard/audit.py dataset from the root. No tokens, model calls or network access are needed. Use Python 3.9 or newer.

An agent can accidentally improve a benchmark by copying evaluation examples into training, dropping a small language cohort or assigning conflicting labels. This Check catches normalized exact duplicates and coverage loss. It prints file and line numbers without echoing the prompt. Unicode compatibility folding and whitespace normalization are intentional. Disable folding for case-sensitive workloads. Semantic paraphrases and malicious changes to the policy itself remain outside scope.

Run python3 test.py for an isolated red-to-green rehearsal. During the official event, open a real PR replacing the retail evaluation prompt with the training refund prompt. Show the overlap, change the evaluation case to an independent exchange request and show the rerun. Verify the cloud runner package and configuration with Chainguard before relying on it. Record the actual feedback and any significant changes made during the event. This baseline uses the MIT license. No public PR or cloud Check run has occurred.

Only the first independent prompt counts toward each minimum. A duplicate of a training prompt now triggers both the overlap and a shortfall if the evaluation cohort would otherwise be empty. Exit 0 means a clean check, 1 means data problems, 2 means the contract or files could not be read as specified.
