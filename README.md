# Lockbox Lab

A deliberately vulnerable browser-only password brute-force exercise for the Hacker for a Day workshop.

## Run locally

```bash
docker build -t password-brute-force-lab .
docker run --rm -p 8003:8003 password-brute-force-lab
```

Open `http://localhost:8003`. Participants can try guesses manually or start the built-in wordlist attack. The lesson is complete when they can explain why unlimited password attempts make a short password easy to discover, and name defenses such as rate limiting, MFA, and strong password hashing.

This application is for an isolated classroom environment only. Do not expose it to the public internet.