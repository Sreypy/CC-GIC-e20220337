# Cloud Lab 10 Submission — Infrastructure as Code

- **Student name:** DOEUNG SREYPY
- **Student ID:** e20220337
- **Learner Lab user name:** `voclabs/user5619314=DOEUNG_SREYPY`
- **Where I ran Terraform (Windows/WSL/macOS/Linux, Terraform version):** Windows PowerShell (`Terraform v1.17.3`)
- **Date completed:** December 15, 2026

## Part 10.1 — AWS CloudFormation

### Stack created

**1. CloudFormation Resources Tab (`01-cf-resources.png`)**
![Stack Resources](images/01-cf-resources.png)

**2. CloudFormation Outputs Tab (`02-cf-outputs.png`)**
![Stack Outputs](images/02-cf-outputs.png)

**3. First EC2 Instance in Browser (`03-cf-browser.png`)**
![Browser Hello World](images/03-cf-browser.png)

### Stack updated

**4. Updated Stack Resources Tab (`04-cf-updated-resources.png`)**
![Updated Resources](images/04-cf-updated-resources.png)

**5. Updated Stack Outputs Tab (`05-cf-updated-outputs.png`)**
![Updated Outputs](images/05-cf-updated-outputs.png)

**6. Second EC2 Instance in Browser (`06-cf-second-browser.png`)**
![Second Instance Browser](images/06-cf-second-browser.png)

**Templates:** [original](cloudformation/CloudFormation_Lab_Template.yaml) · [updated](cloudformation/CloudFormation_Lab_Updated_Template.yaml)

---

## Part 10.2 — Terraform

### S3 bucket, object and policy

**7. Terraform S3 Bucket Apply (`07-tf-s3-apply.png`)**
![S3 Bucket Apply](images/07-tf-s3-apply.png)

**8. Terraform S3 Object Apply (`08-tf-object-apply.png`)**
![Object Apply](images/08-tf-object-apply.png)

**9. S3 Bucket Contents (`09-tf-s3-ls.png`)**
![S3 Object List](images/09-tf-s3-ls.png)

**10. S3 Bucket Policy (`10-tf-bucket-policy.png`)**
![Bucket Policy](images/10-tf-bucket-policy.png)

### Lambda function and function URL

**11. Terraform Lambda Apply (`11-tf-lambda-apply.png`)**
![Lambda Apply](images/11-tf-lambda-apply.png)

**12. Terraform Function URL Output (`12-tf-function-url.png`)**
![Function URL Output](images/12-tf-function-url.png)

**13. Lambda Function URL in Browser (`13-tf-function-url-browser.png`)**
![Function URL Browser](images/13-tf-function-url-browser.png)

### EC2 instance

**14. Security Group `allow-port-3000` (`14-tf-security-group.png`)**
![Security Group](images/14-tf-security-group.png)

**15. Terraform EC2 Public IP Output (`15-tf-public-ip.png`)**
![Public IP Output](images/15-tf-public-ip.png)

**16. React App Running on Port 3000 (`16-tf-react-app.png`)**
![React App](images/16-tf-react-app.png)

**My Terraform code:** [main.tf](terraform/main.tf) · [lambda.py](terraform/lambda.py) · [index.html](terraform/index.html)

---

## Questions

1. **In the CloudFormation Changeset preview of the update, which resources were added, and was the first instance changed or replaced? How can you tell?**
   - **Added resources:** `SecondSecurityGroup` and `SecondInstance` were added (listed with Action `Add`).
   - **First instance (`Instance`):** It was **changed (modified in-place), not replaced**. In the Change set preview table, `Instance` has Action **`Modify`** and Replacement **`False`** (only its `UserData` property changed to display its hostname, so CloudFormation updated the existing EC2 instance without terminating and recreating it).

2. **To remove everything in Part 10.1 you deleted one stack. What is the advantage compared with deleting each resource in the console?**
   - Deleting the single CloudFormation stack removes every resource it provisioned automatically in the proper dependency order (for example, terminating the EC2 instances before deleting the security groups that depend on them). Compared with manual deletion in the console, this saves time, prevents dependency errors, and guarantees no orphaned resources are left behind accruing charges.

3. **Why did you run `terraform init` again before creating the Lambda function?**
   - Task 9 introduced the `data "archive_file" "lambda"` block, which relies on a new provider (`hashicorp/archive`) that was not used in Task 8. Running `terraform init` downloads and installs the `archive` provider plugin and updates `.terraform.lock.hcl` so Terraform can package `lambda.py` into a ZIP archive.

4. **What is stored in `terraform.tfstate`, and why must it not be committed to Git?**
   - `terraform.tfstate` maps the resource blocks in `.tf` configuration files to the real-world cloud resources provisioned in AWS, storing resource IDs, ARNs, public IP addresses, metadata, and dependency relationships. It must not be committed to Git because it can contain sensitive information (such as secrets, keys, or infrastructure metadata) and causes merge conflicts when multiple developers or sessions modify infrastructure state.

5. **The `aws_s3_bucket_acl` block has a `depends_on`. What would go wrong without it?**
   - By default, new S3 buckets enforce `BucketOwnerEnforced` (ACLs disabled) and Block Public Access settings. Without `depends_on` waiting for `aws_s3_bucket_ownership_controls` (`BucketOwnerPreferred`) and `aws_s3_bucket_public_access_block` (`block_public_acls = false`) to finish first, Terraform would try to apply `acl = "public-read"` in parallel with those settings, causing AWS S3 to reject the request with an `AccessControlListNotSupported` or `AccessDenied` error.

6. **Compare CloudFormation and Terraform: name one thing they have in common and one difference you noticed in this lab.**
   - **Similarity:** Both are declarative Infrastructure as Code (IaC) tools—you define the desired end-state of your infrastructure in text files (YAML/JSON or HCL), and the tool automatically resolves resource dependencies to create, update, and destroy all resources cleanly.
   - **Difference:** CloudFormation is AWS-native and manages stack state automatically inside the AWS service without local state files, whereas Terraform is cloud-agnostic (supporting local, AWS, and other providers), runs from a local CLI workflow (`init`, `plan`, `apply`, `destroy`), and tracks infrastructure state locally in `terraform.tfstate`.

---

## Problems and how I solved them (optional)

- **AWS Academy SCP block on `s3:GetBucketObjectLockConfiguration`:** During `terraform apply` for the S3 bucket, the AWS provider failed while reading the bucket's Object Lock configuration because AWS Academy Learner Lab Service Control Policies explicitly deny `s3:GetBucketObjectLockConfiguration`. I resolved this by untainting the created bucket (`terraform untaint aws_s3_bucket.my_bucket`), adding `lifecycle { ignore_changes = all }` to `aws_s3_bucket.my_bucket`, and passing `-refresh=false` on subsequent `terraform apply` and `terraform destroy` commands.
- **Lambda Function URL `403 Forbidden` error:** Opening the generated Lambda Function URL initially returned `Forbidden` because AWS requires both `lambda:InvokeFunctionUrl` and `lambda:InvokeFunction` permissions for public Function URLs. I added a second `aws_lambda_permission` resource granting `lambda:InvokeFunction` to principal `"*"`, re-applied, and the page loaded properly.

---

## Clean up

- [x] Stack `cf-lab-stack` deleted.
- [x] `terraform destroy` finished with `Destroy complete`.