# Maintaining the academic profile

The public profile is rendered from [README.md](README.md) on the default branch of this repository.

Edit the README when research interests, affiliations or publications change. Use ordinary Markdown, descriptive links and publication DOIs. The academic website and Google Scholar profile provide the full research and publication record.

The profile does not require generated graphics, external badges, contribution animations or account-level metrics. Legacy visual assets remain in the repository for reference; they are not displayed on the profile.

The read-only validation workflow checks repository files. To run its checks locally:

```sh
python scripts/validate_profile.py --strict
```

Account-level information (bio, affiliation, location, website and pinned repositories) can be edited in [GitHub profile settings](https://github.com/settings/profile). Pin completed research repositories with documented methods, dependencies, examples, citation information and an appropriate license. Do not publish restricted data, unpublished collaborative work or private contact information.
