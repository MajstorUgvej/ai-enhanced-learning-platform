Known issues in the specification

Problems found on 22 December 2026 in 01-learning-platform.md and business-rules.md. None is decided yet. The suggestions are starting points.

How to use: when planning a milestone, read only its section. Decide each item, update the documents, then delete the item from this file.

M0: Foundation

Nothing.

M1: Accounts, courses, materials
Checks that need a later app. Archiving a course needs assessments, removing a student needs submissions, and downgrading an account needs enrollments, but apps may only import earlier apps. Suggestion: read-only checks use Django reverse relations (e.g. course.assessments), without an import.
Reactivated student. Assessments that closed while the student was removed: not applicable? Suggestion: yes; set enrolled_at to the reactivation time.
M2: Question bank
"Question bank" has two meanings in the business rules (§6.3 and §7.4). Suggestion: all questions of a subject in any status; only approved ones can be used in assessments.
Approved question without a topic. Suggestion: also forbid it with a database constraint.
M3: AI question generation
The AI returns a topic that isn't on the list. Suggestion: keep the draft without a topic; don't retry.
M4: Assessments and taking them
NOT_APPLICABLE can't be created at close, because the student isn't enrolled yet. Suggestion: don't store it; work it out from enrolled_at >= closes_at and no submission.
Wrong MISSED. A student who enrolls just after closing, before the scheduler runs, would get it. Suggestion: create MISSED only if enrolled_at < closes_at.
M5: AI grading and review
Grading starts before the 30-second grace period ends. Suggestion: a separate start_grading job that waits until no submission is IN_PROGRESS.
Closing (in assessments) writes grading fields, which only grading may write. Suggestion: put start_grading and finish_grading in grading.
recover_stuck_answers breaks normal grading. Its limit is 15 minutes, but a full queue takes about 20. Suggestion: 15 minutes after the last attempt; 60 minutes if never attempted.
M6: Publish, appeals, finalize
Failed emails would be retried forever. Suggestion: don't retry permanent rejections; stop retrying temporary errors after 24 hours.
M7: Containers and local Kubernetes
The migrate hook runs before its ServiceAccount and ConfigMap exist. Suggestion: give the Job its own ServiceAccount, created as an earlier hook, and pass its settings from the Helm values.
PostgreSQL in kind must be running before helm install.
M8: AWS
Missing add-ons: the EKS Pod Identity Agent, and something that ships logs to CloudWatch (e.g. Fluent Bit, aws-for-fluent-bit v2.32.5 or newer).
Missing IAM roles for the AWS Load Balancer Controller, KEDA and the log shipper.
EKS control-plane log group can reappear after terraform destroy and break the next apply. Suggestion: turn control-plane logging off.
seed_demo refuses to run in production, but must run on EKS, which uses production settings. Suggestion: let prod.py read the existing ALLOW_DEMO_SEED setting from an environment variable, off by default. DEMO_ADMIN_PASSWORD must then be a strong password from SSM, because the admin panel is public.
SES sandbox rejects the seeded students' addresses. Suggestion: use SES mailbox simulator addresses.
HTTPS settings are missing (decided on 23 December 2026: add them in M8, together with CloudFront). In prod.py: secure cookies and CSRF_TRUSTED_ORIGINS, without which the admin login fails behind CloudFront. In CloudFront: HSTS and the redirect to HTTPS. Not in Django, because it sees only plain HTTP: it would never send HSTS, and its redirect would loop.
Day-1 check 8 (ALB free trial, §18.10) can't be done on day 1. Suggestion: do it after the first cloud session.
When the specification is deleted
It says London is in the EU. It isn't, so don't copy that anywhere.
business-rules.md links to spec sections. Remove those links.
