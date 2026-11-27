# Package Control release guide

English · [简体中文](release.md)

The package name is `ArkTS`. The first version was `0.1.0`, and `0.1.1` was prepared for Package Control. The declared minimum is Sublime Text 4 build 4107. See the test results for the build used in verification.

The package runs without Python, Node.js, network access, or DevEco Studio.

## Release prerequisites

- The project uses the MIT license with copyright attributed to `ArkTS contributors`.
- The public repository was verified through the GitHub API on 2026-11-06. [Source repository](https://github.com/tinysniper/sublime-arkts)
- Use screenshots from Sublime Text to show the sample code and symbol navigation. Identify the color scheme used.

## Release checks

1. Run `py -3 tools/build.py` and check the generated `dist/ArkTS.sublime-package`.
2. Follow the README to run the engine checks in an isolated portable copy of Sublime Text. Confirm that the `errors` list is empty. [README](../README.md)
3. Install the generated package and check highlighting, Ctrl+R, snippets, indentation, comment commands, and folding. Check readability with common color schemes.
4. Update the README, changelog, and license as needed. Confirm that the version matches the Git tag.
5. Push the source and a tag that matches `VERSION`. Keep the engine test script in `tests/` and out of the runtime package.

## Package Control submission

Follow the current submission guide and the instructions in the channel repository. [Submission guide](https://docs.sublimetext.io/guide/package-control/submitting.html) · [Channel repository](https://github.com/sublimehq/package_control_channel)

Add the package to `repository/a.json` in alphabetical order and open a pull request. The entry specifies the package `name`, the public repository URL in `details`, and a release rule with `sublime_text` set to `>=4107` and `tags` set to `true`. Check that the tagged archive excludes tests and tools. [Channel entry](package-control-entry.json)

The initial channel lookup on 2026-11-06 found no entry named ArkTS and confirmed schema version `3.0.0`. Version `0.1.1` adds archive exclusions and a settings entry in the menu and Command Palette. [Submission PR](https://github.com/sublimehq/package_control_channel/pull/9651)

For future releases, update `VERSION` and `CHANGELOG.md`, run the checks, and push a new semantic version tag. Package Control picks up the tag when it refreshes the channel.
