# Cloud Lab 5 Submission — AWS Database Lab

- **Student name:** Doeung Sreypy
- **Student ID:** `e20220337`
- **Learner Lab user name:** `voclabs/user5619314=DOEUNG_SREYPY`
- **Date completed:** November 29, 2026

---

## 1. Security Group Rules

`aws-database-options-security-group` with its inbound rules (SSH port 22, Custom TCP ports 8000 and 5173) and its outbound rule.

![Security group rules](images/01-security-group.jpg)

## 2. EC2 Instance Running

`aws-database-options-lab-instance` (`i-038fa073329d25984`) in the **Running** state with `aws-database-options-security-group` attached.

![EC2 instance running](images/02-ec2-running.jpg)

## 3. S3 Bucket

Your `clab-imagestore-972820656280` bucket with its public access settings and bucket policy visible.

![S3 bucket permissions](images/03-s3-bucket.jpg)

## 4. RDS DB Instance

`aws-dbo-sql` with the status **Available** and its endpoint (`aws-dbo-sql.cji088o0k14y.us-east-1.rds.amazonaws.com`) visible.

![RDS DB instance](images/04-rds-sql.jpg)

## 5. Aurora DB Status

The `aws-dbo-aurora` cluster with the status **Available** and its writer (`aws-dbo-aurora.cluster-cji088o0k14y.us-east-1.rds.amazonaws.com`) and reader (`aws-dbo-aurora.cluster-ro-cji088o0k14y.us-east-1.rds.amazonaws.com`) endpoints visible.

![Aurora DB status](images/05-aurora-cluster.jpg)

## 6. DynamoDB Table

The `posts` table with the status **Active** and its partition key `post_id` visible.

![DynamoDB table](images/06-dynamodb-table.jpg)

## 7. Application Configuration and Testing

The EC2 instance terminal after `npm start`, showing that the application started.

![Application started in the terminal](images/07-app-start.jpg)

The application running in your browser at `http://3.84.23.111:5173`, with the address bar visible.

![Application in the browser](images/08-app-browser.jpg)

## 8. Final Infrastructure

One collage of the resources you created: EC2 instance, security group, RDS and Aurora databases, DynamoDB table and S3 bucket.

![Final infrastructure](images/09-final-infrastructure.jpg)

## 9. Signup and Sample Post

The signup or login page and a sample post you created.

![Signup and sample post](images/10-signup-post.jpg)

## Errors and troubleshooting (optional)

1. **Duplicate code paste in `backend.py` (`SyntaxError: invalid syntax` on line 238):**
   - **Cause:** Pasting the `backend.py` code block twice into `cat > /DatabaseOptions/backend.py` concatenated a second `AURORA_WRITER_HOST` declaration directly onto the end of `uvicorn.run(...)` without a newline, causing `fastapi run backend.py` to exit with code `1`.
   - **Fix:** Truncated the duplicate lines from line 238 onward using `sed`, restored the final `uvicorn.run` statement, and verified valid syntax with `python3 -m py_compile /DatabaseOptions/backend.py` before restarting `npm start`.

2. **"Sign up failed" error toast on `http://3.84.23.111:5173/signup`:**
   - **Cause:** When editing `/DatabaseOptions/socialmedia/src/Pages/axiosConfig.js` in `nano`, an accidental trailing character prompted `nano` to save under a different filename (`axiosConfig.jsy`), leaving the unedited `http://<Your_Instance_PublicIP>:8000` placeholder in `axiosConfig.js`. As a result, browser requests never reached the FastAPI backend on port `8000`.
   - **Fix:** Overwrote `axiosConfig.js` cleanly with `baseURL: 'http://3.84.23.111:8000'`, removed the stray `.jsy` file, and restarted the servers.

---

## Questions

1. **Signup writes to the Aurora writer endpoint and login reads from the reader endpoint. Your cluster has no Aurora Replica. Which instance answers the reader endpoint, and why does the application still work?**
   - The **primary (writer) DB instance** answers queries sent to the Aurora reader endpoint when no Aurora Replicas exist in the cluster. Aurora's reader endpoint performs DNS load balancing across all available read-capable instances in the cluster; because the primary instance supports both read and write operations and is the sole instance available, AWS routes the read traffic to it automatically, allowing `/login` and `/all` queries to succeed seamlessly.

2. **A post is split between the `user_post` table in RDS and the `posts` table in DynamoDB. What does each one store, and how does `/get_posts` join them?**
   - **RDS MySQL (`user_post` table):** Stores relational post metadata—specifically `id` (the generated post identifier) and `username` (the author of the post).
   - **DynamoDB (`posts` table):** Stores the unstructured/semi-structured post payload keyed by `post_id`, including `title`, `content`, and (when an image is uploaded) the `media` S3 object URL.
   - **How `/get_posts` joins them:** Because SQL and NoSQL engines cannot perform a native database `JOIN`, `/get_posts` performs an **application-side join**: it first executes `SELECT id, username FROM user_post` on RDS MySQL, then loops over each returned row in Python, queries DynamoDB (`table.get_item(Key={'post_id': post_id})`) using the relational `id`, attaches the `username` field from RDS to the retrieved DynamoDB item dictionary, and returns the combined list.

3. **The post ID is the username followed by the time (`%H:%M:%S`). What happens if the same user publishes two posts in the same second, or on two different days at the same time?**
   - Both scenarios generate an **identical `id` string** (e.g., `alice14:30:05`), causing a **primary key collision**:
     - If `id` is enforced as a `PRIMARY KEY` or `UNIQUE` key in RDS `user_post`, the `INSERT INTO user_post` statement fails with a duplicate-entry error and returns HTTP `500` ("Error creating Post").
     - Even if RDS `user_post` lacks a uniqueness constraint and inserts a second row, DynamoDB's `table.put_item()` uses `post_id` as its partition key and **silently overwrites** the earlier post's title, content, and media URL with the new post, causing both RDS records to display the newer post's content in `/get_posts`.
     - Including the full date, milliseconds, or a UUID (`uuid4()`) in the ID prevents collisions.

4. **Why does the post content go into DynamoDB instead of a SQL table, according to the lab's database design?**
   - Post content is semi-structured and variable in schema—some posts contain optional fields like a `media` URL while others contain only text, and future social media features (such as tags, reactions, or comments) can vary per item without requiring rigid schema migrations (`ALTER TABLE`). DynamoDB's schemaless key-value/document model handles variable attributes natively while offering single-digit millisecond key lookups by `post_id` and effortless horizontal scaling for high-volume feed reads, whereas relational SQL is reserved for structured entities and metadata (`users` and `user_post`).

5. **The `users` table stores the password exactly as the user typed it, and the S3 bucket allows anyone to read its objects. Name one risk of each choice.**
   - **Storing plaintext passwords in `users`:** Anyone who gains read access to the database, backups, query logs, or `/all` endpoint (for instance via SQL injection or compromised credentials) immediately obtains every user's raw password, enabling full account takeover and credential-stuffing attacks across other services where users reuse passwords. Passwords should instead be salted and hashed with a strong slow hashing algorithm such as `bcrypt` or `Argon2`.
   - **Public read access on the S3 bucket:** Any unauthenticated user on the internet can view, download, or scrape all uploaded user media files directly via their S3 URLs—or list bucket contents if `s3:ListBucket` is exposed—exposing private photos without authorization and potentially incurring unexpected data-transfer charges from hotlinking or automated scraping.

## Clean up

- [ ] EC2 instance terminated and `aws-database-options-security-group` deleted.
- [ ] RDS instance `aws-dbo-sql` and Aurora cluster `aws-dbo-aurora` deleted.
- [ ] S3 bucket emptied and deleted.
- [ ] DynamoDB table `posts` deleted.