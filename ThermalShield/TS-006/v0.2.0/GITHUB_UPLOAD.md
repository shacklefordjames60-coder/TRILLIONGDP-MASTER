# Private GitHub upload

Suggested repository: `JShackleford-ThermalShield-TS006` (not created by this package).

1. Sign in at https://github.com/new and create an empty **Private** repository. Do not initialize a README, add a license, or publish a release.
2. Extract this ZIP. Review the contents, including the original screenshot, before sharing. Keep the archive backed up separately.
3. In the extracted folder, run `python3 tools/verify.py` (optional integrity check if Python is installed).
4. Either use GitHub's Add file → Upload files to upload the extracted files and directories, or use the terminal commands below. Replace YOUR-USERNAME with your actual account name. Authenticate through your normal GitHub workflow; never embed tokens in the URL.

```sh
git init -b main
git add .
git commit -m "Archive ThermalShield TS-006 concept v0.2.0"
git remote add origin https://github.com/YOUR-USERNAME/JShackleford-ThermalShield-TS006.git
git push -u origin main
git tag -a v0.2.0 -m "Concept archive; not qualified"
git push origin v0.2.0
```

5. Check that the repository remains private and the commit appears remotely. Record the remote URL, commit SHA and observed remote date in your own separate custody log. Do not amend or backdate the first commit. For later revisions create new commits and regenerate the manifest with a separately reviewed process. Do not use GitHub Pages or public releases.

No repository has been created, modified or pushed by this archive generation.
