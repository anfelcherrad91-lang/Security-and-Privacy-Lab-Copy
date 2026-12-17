# Security and Privacy Lab Work
**Course:** Medicine Big Data  
**University:** University of Setif  
**Language:** Python 3  
**Dependencies:** Python standard library only

## Project contents
- `exercise_01_access_control.py` — DAC, RBAC, MAC and ABAC.
- `exercise_02_authentication.py` — password hashing, OTP and MFA simulation.
- `exercise_03_iam.py` — menu-driven Identity and Access Management application.
- `exercise_04_sso.py` — local SSO and identity federation simulation.

## How to run
Open a terminal in this folder and run each file separately:

```bash
python exercise_01_access_control.py
python exercise_02_authentication.py
python exercise_03_iam.py
python exercise_04_sso.py
```

For Exercise 03, the script first runs the required demonstration and then opens the interactive menu. Enter `0` to exit the menu.

## Important notes
- All names and credentials are fictitious demonstration data.
- Exercise 02 displays the generated OTP in the console for teaching purposes. A real application would deliver it through a separate channel.
- Exercise 04 uses simulated local tokens and assertions. It is not a real SSO or federation implementation.
- Do not use real passwords, personal accounts, or actual patient information.

## Exercise 01 - Short answers
1. **Main difference between DAC and MAC:** DAC lets the resource owner decide who receives access. MAC uses centrally defined security labels and user clearance levels; users cannot freely change these decisions.
2. **Why RBAC is common:** permissions are grouped by job role, making administration easier and more consistent.
3. **ABAC flexibility:** ABAC can consider multiple attributes, such as department, role, resource and time, rather than role alone.
4. **Least privilege:** give each user only the permissions needed for their duties, and remove permissions that are no longer required.

## Exercise 02 - Short answers
1. **Identification vs authentication:** identification is claiming an identity (for example, entering a username); authentication verifies that claim.
2. **Three authentication factor categories:** knowledge (something you know), possession (something you have), and inherence (something you are).
3. **Why a password alone may be insufficient:** it can be guessed, reused, stolen or exposed in phishing.
4. **Why OTP should be unpredictable, short-lived and one-use:** this reduces guessing, interception/replay and the time available to misuse a code.
5. **Is this a real authenticator app?** No. It is a simplified demonstration. Real authenticator systems use standardized time- or counter-based algorithms and secure enrollment and key handling.

## Exercise 03 - Short answers
1. **IAM:** Identity and Access Management manages digital identities and controls what those identities can access.
2. **Joiner, mover, leaver:** create access when someone joins; update access when their role changes; remove or disable access when they leave.
3. **Why update permissions:** old permissions may no longer be needed and can create unauthorized access.
4. **Purpose of an audit log:** it records important actions so administrators can review activity, investigate incidents and demonstrate accountability.
5. **How IAM supports least privilege:** it assigns role-based permissions and updates or removes them as responsibilities change.

## Exercise 04 - Short answers
1. **Problem SSO solves:** users authenticate once and can access multiple trusted services without signing in separately to each one.
2. **SSO vs identity federation:** SSO is the sign-in experience across services; federation establishes trust between separate identity domains or organizations.
3. **IdP and SP:** the Identity Provider authenticates the user and issues an identity/session token; the Service Provider offers the application and validates that token.
4. **Why validate issuer, audience and expiration:** issuer checks who created the assertion; audience checks it is intended for this service; expiration prevents use after its validity period.
5. **Two technologies/standards:** SAML 2.0 and OpenID Connect.
6. **Why the local simulation is insufficient:** real deployments require secure protocols, TLS, robust token/signature validation, key management, session protection and configured organizational trust.

## Before Moodle submission
1. Run all four Python files and check that they execute without errors.
2. Upload all four `.py` files and this `README.md` to one GitHub repository.
3. Copy the repository URL and submit that URL on Moodle if your professor requested a GitHub link.
4. Follow any additional Moodle instructions about required file uploads or report format.
