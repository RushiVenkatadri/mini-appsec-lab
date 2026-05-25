# Mini AppSec Lab

A deliberately vulnerable Flask web application created for learning and practicing Application Security concepts.

## Features
- Login system
- Session handling
- Vulnerable IDOR account page
- User-controlled request parameter vulnerability

## Vulnerability
This application contains an intentional IDOR vulnerability where account information can be accessed by changing the `id` parameter.

Example:
```text
/account?id=wiener
```

can be changed to:

```text
/account?id=carlos
```

## Technologies Used
- Python
- Flask
- HTML

## Skills Demonstrated
- Application Security
- Authentication
- Access Control Testing
- IDOR
- Burp Suite Testing
- Web Security Fundamentals
