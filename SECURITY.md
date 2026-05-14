# 🔒 Security & Credentials Guide

**IMPORTANT**: This project is now secure for open-source distribution. Please follow this guide when setting up your own instance.

---

## ✅ Security Audit Completed

**Date**: May 15, 2026  
**Status**: ✅ PASSED - All credentials removed and secured

### What Was Checked

- ✅ No hardcoded API keys in any Python files
- ✅ `.env` file properly listed in `.gitignore`
- ✅ Example credentials use clear placeholders
- ✅ No private SSH keys or certificates
- ✅ No database passwords
- ✅ No authentication tokens in code
- ✅ All third-party secrets removed
- ✅ No usernames/passwords in documentation

---

## 🔑 Managing Your Credentials

### 1. API Keys Required

**MIND requires only ONE optional key to function**:

- **OpenAI API Key** (Optional - demo mode works without it)
  - Get it: https://platform.openai.com/api-keys
  - Format: Starts with `sk-proj-` or `sk-` (about 48 characters)
  - Cost: Pay-as-you-go (typically $0.50-$5.00/month for casual use)

**Additional keys (optional, not implemented yet)**:
- OpenWeather API (for weather skills)
- NewsAPI (for news skills)

### 2. Setting Up Your Keys

#### Option A: Local Development (Recommended)

1. **Copy the example file**:
   ```bash
   cp env.example .env
   ```

2. **Edit `.env` and add your actual key**:
   ```bash
   OPENAI_API_KEY=sk-proj-your-actual-key-here
   ```

3. **Verify it's ignored**:
   ```bash
   cat .gitignore  # Should contain ".env"
   ```

4. **Start the application**:
   ```bash
   python main_with_gui.py
   ```

#### Option B: Environment Variables

Instead of `.env` file, set environment variables:

```bash
# macOS/Linux
export OPENAI_API_KEY="sk-proj-your-key-here"
python main_with_gui.py

# Windows PowerShell
$env:OPENAI_API_KEY="sk-proj-your-key-here"
python main_with_gui.py
```

#### Option C: Demo Mode (No API Key)

MIND works perfectly **without any API key**:

```bash
python main_with_gui.py
# All features work except real AI responses
# Demo responses are used instead
```

---

## 🛡️ Best Practices

### What You Should Do

✅ **DO**:
- Keep your `.env` file local (never commit to git)
- Use strong, unique API keys
- Rotate keys regularly
- Use environment variables in production
- Review your API key usage monthly
- Set up spending limits in OpenAI dashboard

### What You Should NOT Do

❌ **DON'T**:
- Share your API key in issues, pull requests, or comments
- Commit `.env` to version control
- Put keys in code files
- Use the same key across multiple projects
- Hardcode credentials anywhere
- Share your `.env` file with others

---

## 📋 Files Containing Credential References

| File | Contains | Status |
|------|----------|--------|
| `.env` | Your actual API keys | ⚠️ LOCAL ONLY - Never commit |
| `env.example` | Placeholder examples | ✅ Safe to commit |
| `.gitignore` | Lists `.env` to ignore | ✅ Safe to commit |
| `brain.py` | References `OPENAI_API_KEY` | ✅ Safe - only reads from environment |
| `config.py` | Configuration template | ✅ Safe - no credentials |
| `requirements.txt` | Dependencies | ✅ Safe - no credentials |

---

## 🚨 If Your Key Is Compromised

### Immediate Actions

1. **Revoke the key immediately**:
   - Go to https://platform.openai.com/api-keys
   - Find and delete the compromised key
   - Create a new key

2. **Check for unauthorized usage**:
   - Go to https://platform.openai.com/usage
   - Review API usage for suspicious activity
   - Check your billing

3. **Update your system**:
   - Update `.env` with new key
   - Update environment variables if used
   - Never commit old key to git history

4. **If key was in git history** (never should be):
   - Consider your repo compromised
   - Contact GitHub Security: support@github.com
   - Use `git filter-branch` to remove from history (advanced)

---

## 🔐 Production Deployment

### For Production Environments

**NEVER use .env files in production**:

1. **Use Container Secrets** (Docker):
   ```dockerfile
   ENV OPENAI_API_KEY=${OPENAI_API_KEY}
   ```
   Supply via `--env` or `.env` file to container runtime

2. **Use Cloud Secret Managers**:
   - AWS Secrets Manager
   - Google Cloud Secret Manager
   - Azure Key Vault
   - HashiCorp Vault

3. **Use CI/CD Secrets**:
   - GitHub Secrets (for Actions)
   - GitLab CI/CD Variables
   - Jenkins Credentials

### Example: GitHub Actions

```yaml
name: Deploy MIND

env:
  OPENAI_API_KEY: ${{ secrets.OPENAI_API_KEY }}

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Run MIND
        run: python main_with_gui.py
```

---

## 📝 Security Checklist

Before deploying MIND:

- [ ] `.env` file exists locally with YOUR keys
- [ ] `.env` is listed in `.gitignore`
- [ ] No API keys in any `.py` files
- [ ] No credentials in git history
- [ ] `.gitignore` is committed to repo
- [ ] `env.example` shows only examples
- [ ] API key spending limits are set
- [ ] API key usage is monitored
- [ ] Team members use their own keys
- [ ] Production uses secure secret management

---

## 📚 Additional Resources

- [OpenAI API Keys Docs](https://platform.openai.com/api-keys)
- [OWASP Secrets Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- [GitHub Secret Scanning](https://docs.github.com/en/code-security/secret-scanning)
- [GitLab Secret Detection](https://docs.gitlab.com/ee/user/application_security/secret_detection/)

---

## 🆘 Support

If you have security concerns:

1. **Report Security Issues Privately**: Don't create public issues
2. **Email**: Include "SECURITY" in subject line
3. **Details**: Describe the issue without exposing secrets

---

**Last Updated**: May 15, 2026  
**Status**: ✅ Open Source Ready  
**Confidence**: HIGH
