# Cloud Lab 3 Challenge Submission — Secure S3 Bucket

- **Student name:** DOEUNG SREYPY
- **Student ID:** e20220337
- **Learner Lab user name:** voclabs/user5619314
- **Bucket name:** clab-datastore-5619314
- **Date completed:** December 11, 2026

---

## 1. Bucket

![Bucket list](images/01-bucket.png)

## 2. Object ownership

![Object Ownership](images/02-object-ownership.png)

## 3. Public access policy

![Bucket policy](images/03a-bucket-policy.png)

![Public object loaded in the browser](images/03b-public-object.png)

![Private object denied](images/03c-private-object.png)

My policy is in [bucket-policy.json](bucket-policy.json). Explain which line limits public access to the `public/` folder:

The `"Resource": "arn:aws:s3:::clab-datastore-5619314/public/*"` line limits public read access (`s3:GetObject`) strictly to objects inside the `public/` prefix[cite: 6]. Because Amazon S3 denies all requests by default unless explicitly allowed, any object at the bucket root or under other prefixes does not match `public/*` and remains private.

## 4. Versioning

![Versioning enabled](images/04-versioning.png)

## 5. Lifecycle rule

![Lifecycle rule](images/05-lifecycle.png)

---

## Questions

1. **You turned off parts of Block Public Access for this bucket. Why was that needed, and why is it still safe for the objects outside `public/`?**
   Turning off **Block all public access** (specifically the settings that block public bucket policies) was necessary so AWS S3 would allow attaching a bucket policy with `"Principal": "*"`. Objects outside `public/` remain safe because S3 enforces implicit deny by default, and the bucket policy's `Resource` ARN restricts `s3:GetObject` exclusively to `arn:aws:s3:::clab-datastore-5619314/public/*`[cite: 6].

2. **What is a noncurrent version? Give an example from your own test.**
   A **noncurrent version** is an older version of an object that is preserved in a version-enabled bucket when a newer version with the same key is uploaded or when the object is deleted without specifying a version ID. For example, after uploading `public/index.html` and then uploading an updated `public/index.html` file to overwrite it, the newly uploaded file becomes the **current version**, while the original `public/index.html` automatically becomes a **noncurrent version** with its own unique Version ID.

3. **Why move noncurrent versions to S3 Standard-IA instead of deleting them?**
   Moving noncurrent versions to **S3 Standard-IA (Infrequent Access)** reduces storage costs for older files that are rarely accessed while still keeping them immediately retrievable for rollback, auditing, or accidental-overwrite recovery—whereas deleting them permanently removes the ability to restore previous versions of the tourism board's web pages.

## AI note (optional)

When the S3 Console's inline bucket-name check displayed a false *"Bucket with the same name already exists"* error due to Learner Lab permission limits on pre-check APIs, an AI assistant suggested creating the bucket via AWS CloudShell (`aws s3api create-bucket --bucket clab-datastore-5619314 --region us-east-1`). I verified this by running the command in CloudShell and confirming the bucket appeared in the S3 Buckets console in `us-east-1`[cite: 5].

## Clean up

- [x] All object versions deleted and the bucket deleted.