## OWASP Top 10 Code Fix Assignment
## 04/20/26

For this assignment, I went through the 10 vulnerable code examples that were provided and fixed each one. For every example, I explained what the issue was, why it is a security problem, and how my fix improves it.

The examples cover multiple OWASP Top 10 categories such as broken access control, cryptographic failures, injection, insecure design, and more.


## 1. Broken Access Control (Node.js)

What is the issue:
This code lets anyone access any user profile just by changing the userId in the URL. There is no check to see if the person requesting the data is allowed to view it.

Why this is bad:
A user could view other users’ private information just by guessing or changing IDs in the URL.

Fix:
I added an authentication check and made sure the user can only access their own profile unless they are an admin.

Why the fix works:
Now the system verifies permissions before returning data, so users cannot access accounts that are not theirs.


## 2. Broken Access Control (Flask)

What is the issue:
This route also allows access to any user account just by entering an ID, with no verification.

Why this is bad:
Anyone could retrieve sensitive account data without being authorized.

Fix:
I added a login requirement and checked that the logged-in user matches the requested account (or is an admin).

Why the fix works:
It prevents unauthorized users from accessing accounts they do not own.



## 3. Cryptographic Failures (Java)

What is the issue:
The code uses MD5 to hash passwords, which is outdated and insecure.

Why this is bad:
MD5 is very fast and can be cracked easily with modern tools.

Fix:
I replaced it with PBKDF2 using SHA-256 and added a random salt.

Why the fix works:
This makes password hashing much stronger and harder to crack.



## 4. Cryptographic Failures (Python)

What is the issue:
This code uses SHA-1 for hashing passwords.

Why this is bad:
SHA-1 is no longer considered secure and can be broken.

Fix:
I used PBKDF2 with SHA-256 and added a random salt.

Why the fix works:
This slows down attacks and makes each password hash unique.



## 5. Injection (Java SQL Injection)

What is the issue:
The SQL query is built by directly adding user input into the string.

Why this is bad:
An attacker could inject malicious SQL and access or modify the database.

Fix:
I used a prepared statement with a parameter instead of string concatenation.

Why the fix works:
The database treats user input as data, not as executable code.



## 6. Injection (Node.js NoSQL Injection)

What is the issue:
The app directly uses user input in a database query without validation.

Why this is bad:
Attackers could manipulate the query and access data they should not.

Fix:
I validated the input and restricted it to safe characters only.

Why the fix works:
This prevents unexpected or malicious input from changing the query behavior.



## 7. Insecure Design (Flask Password Reset)

What is the issue:
The password reset function allows anyone to change a password using just an email.

Why this is bad:
Someone could reset another user’s password without permission.

Fix:
I added a reset token system with expiration and hashed the new password.

Why the fix works:
Now only someone with a valid token can reset the password, making it secure.



## 8. Software and Data Integrity Failures

What is the issue:
The app loads a script from a CDN without verifying it.

Why this is bad:
If the external script is changed or hacked, it could run malicious code.

Fix:
I added Subresource Integrity (SRI) and pinned the script version.

Why the fix works:
The browser checks the script’s hash before running it.



## 9. Server-Side Request Forgery (SSRF)

What is the issue:
The app makes a request to any URL the user enters.

Why this is bad:
Attackers could make the server access internal systems or sensitive data.

Fix:
I restricted allowed hosts, blocked private IPs, and validated the URL.

Why the fix works:
This prevents the server from being used to access unsafe or internal resources.



## 10. Identification and Authentication Failures

What is the issue:
The code compares plain text passwords.

Why this is bad:
Passwords could be exposed or easily stolen.

Fix:
I used bcrypt to hash and verify passwords securely.

Why the fix works:
Passwords are no longer stored or compared as plain text, making authentication safer.



## OWASP References

I used OWASP Top 10 (2021) as a reference for all vulnerabilities:

https://owasp.org/Top10/



## Summary

Overall, this assignment showed how small mistakes in code can lead to serious security issues. Fixing them usually involves adding proper validation, authentication, encryption, and better design decisions.