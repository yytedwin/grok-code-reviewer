# Code Review — reviewer.py

- **Input:** code file, 119 lines
- **Mode:** dry-run (no API call made)

  ## Review scaffold

  ### Summary
  - [dry-run] The live review would fill this section from the checklist below.

    ### Correctness risks
    - [dry-run] The live review would fill this section from the checklist below.

      ### Security issues
      - [dry-run] The live review would fill this section from the checklist below.

        ### Style & clarity
        - [dry-run] The live review would fill this section from the checklist below.

          ### Suggested fixes
          - [dry-run] The live review would fill this section from the checklist below.

            ## Checklist the live review applies

            - [ ] Correctness: logic errors, off-by-one, unhandled edge cases, wrong assumptions about inputs
                  - [ ] Security: injection, unsafe deserialization, secrets in code, missing input validation, overly broad permissions
            - [ ] Error handling: swallowed exceptions, missing timeouts/retries where the code depends on them, resource leaks
                  - [ ] Style & clarity: naming, dead code, duplicated logic, comments that disagree with the code
            - [ ] Fixes: for each real finding, a concrete suggested change

                  ## Rules in force

                  - Cite line numbers when possible
            - Never invent APIs or library behaviour
              - Say "insufficient context" instead of guessing

                ## First lines of input (for reference)

                ```
                #!/usr/bin/env python3
                """Grok Code Reviewer: structured Markdown review of a code file or diff.

                Zero dependencies. Dry-run works without an API key; live mode calls the
                xAI (Grok) API via its OpenAI-compatible endpoint using only urllib.
                """
                import argparse, json, os, sys, urllib.request
                from prompts import REVIEW_PROMPT

                API_URL = "https://api.x.ai/v1/chat/completions"
                ... (109 more lines)
                ```
                
