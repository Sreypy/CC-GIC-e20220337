# Cloud Lab 8 Submission — Cost Estimation

- **Student name:** DOEUNG SREYPY
- **Student ID:** e20220337
- **Date completed:** December 12, 2026
- **Public estimate link:** https://calculator.aws/#/estimate?id=9dfd6254a2bdb6ab350fa8af8bcefd6a5962ebb3
- **CSV export:** [`estimate.csv`](estimate.csv)

---

## Screenshots

### 1. Services added
![Services added](images/01-services-added.png)

### 2. Load balancer configuration
![Load balancer configuration](images/02-load-balancer.png)

### 3. EC2 configuration
![EC2 configuration](images/03-ec2.png)

### 4. Cost summary

| Service | Monthly cost (USD) | 12-month cost (USD) |
| :--- | :---: | :---: |
| **Elastic Load Balancing** | $51.47 | $617.64 |
| **Amazon EC2** | $29.86 | $358.32 |
| **Amazon RDS for MySQL** | $285.07 | $3,420.84 |
| **Total** | **$366.40** | **$4,396.80** |

![Cost summary](images/04-summary.png)

### 5. CSV export
![CSV export](images/05-csv-export.png)

### 6. Shared link
![Shared link](images/06-share-link.png)

---

## Questions

1. **Which service costs the most in your estimate? Give one reason from its configuration.**
   **Amazon RDS for MySQL** is the most expensive service in the estimate (~$285.07/month, or ~$3,420.84/year). A major driver of this cost is its **Multi-AZ deployment** configuration on a `db.m6g.large` instance with `100 GB` of General Purpose SSD (`gp2`) storage, which provisions and maintains a synchronous standby replica in a second Availability Zone—effectively doubling the compute and storage charges compared to a single-instance deployment.

2. **Change the RDS deployment from Multi-AZ to Single-AZ (do not save it in your shared estimate). How does the RDS cost change, and what do you lose by choosing Single-AZ?**
   - **Cost change:** Switching from Multi-AZ to Single-AZ cuts the RDS monthly and 12-month cost roughly in **half** (dropping from ~$285.07/month to ~$142.54/month), because AWS no longer provisions or bills for the standby database instance and redundant storage in a second Availability Zone.
   - **What you lose:** You lose **high availability, synchronous data replication, and automatic failover**. If the primary Availability Zone experiences an outage, hardware failure, or scheduled maintenance window, the database goes offline until it is manually restored or rebuilt, creating downtime and potential data loss.

3. **The EC2 workload uses Daily spike traffic (1 instance, 2 at peak). Why is this cheaper than running 2 instances all the time?**
   With **On-Demand** pricing, AWS bills EC2 compute strictly by the hour/second an instance is actively running. Running 2 instances continuously (`24/7`) bills for 2 instances across all ~730 hours of the month, whereas the **Daily spike traffic** pattern runs only 1 baseline instance most of the day (and on weekends) and launches the second instance only during the weekday peak window—saving compute charges whenever peak capacity is not needed.

4. **Why is it useful to estimate the cost of an architecture before deploying it?**
   Estimating costs upfront prevents unexpected cloud bills and budget overruns before provisioning real infrastructure. It allows architects to compare trade-offs across regions, instance sizes, scaling schedules, and high-availability tiers (such as Multi-AZ vs. Single-AZ or On-Demand vs. Reserved Instances) so the design meets both performance/reliability goals and budget constraints from day one.

---
