# Final Sprint Retrospective

**Project:** Harborlight Logistics – Applied Data Science
**Course:** INET 4031
**Date:** December 11, 2026

## What Went Well

I successfully created a data science pipeline that generated and analyzed 10,003 synthetic incident records. The pipeline produced data quality results, CSV reports, visualizations, statistical analysis, and staffing recommendations.

I also successfully reproduced the analysis on a fresh Ubuntu VM. The generated outputs matched the original results without differences.

## Challenges

The biggest challenge was rebuilding the supporting infrastructure. PostgreSQL failed to start correctly because of storage permissions and AppArmor restrictions. I spent time reviewing logs, testing different configurations, and communicating with the TA.

With the TA's guidance, I corrected the storage ownership and applied a targeted AppArmor exception. PostgreSQL successfully started, and I was able to verify the web application, Prometheus monitoring, and automatic database backups.

## What I Learned

This project helped me understand the importance of troubleshooting, documentation, security, and reproducibility. I learned that an application working on one VM does not guarantee that it will work on another VM without the correct configuration.

I also learned how to use data analysis to support business decisions. My analysis recommended six concurrent agents during peak hours and seven if ticket volume increases by 20%, based on the simulated workload and staffing assumptions.

## What I Would Improve

If I completed this project again, I would test the rebuild process earlier, document installation requirements as I work, and perform more frequent infrastructure checks.

I would also review the PostgreSQL security exception, test database restoration, and perform another clean rebuild using the updated documentation.

## Conclusion

This project improved my confidence in Linux, Kubernetes, OpenTofu, GitHub, Python, and data analysis. Although the rebuild was challenging, I learned how to identify problems, ask for help, and work through issues instead of giving up. These are skills I can use in my future IT career.