## Building from source

### Dependencies

Rhino / Grasshopper (at least v6)
- We need the RhinoCommon.dll and Grasshopper.dll

Hive.IO:
- .NET Framework v4.5
- Nuget Packages (check [packages.config](https://github.com/architecture-building-systems/hive/blob/master/src/Hive.IO/Hive.IO/packages.config) for more details):
  - [Newtonsoft.JSON](https://www.nuget.org/packages/Newtonsoft.Json)
  - [OxyPlot.Core](https://www.nuget.org/packages/OxyPlot.Core)
  - [OxyPlot.WindowsForms](https://www.nuget.org/packages/OxyPlot.WindowsForms)
- Python 2.7 (for some data preparation scripts)
  - Packages
    - pyyaml
    - jsonschema

Setup (see the [dedicated readme](https://github.com/architecture-building-systems/hive/blob/master/setup/README.md)):
- MSBuild (installed with Visual Studio, assumes v2019 Community)
- [NSIS](https://nsis.sourceforge.io/Download)
- [Solar model](https://github.com/christophwaibel/GH_Solar_V2) (the `dll` and `gha` are already deposited here in Hive, but the repo is where you could get the newest version)

### Source code (`hive`)

Use `setup\build.cmd` to build everything and create the installer. It builds:
- `src\Hive.IO`
- creates `setup\Setup_Hive.exe` 

Also, if new `Hive.Core` components are added, they need to be specified in the `build.cmd`

### Wiki (`hive.wiki`)

The wiki is part of a separate repo called `hive.wiki`, as this is not part of the regular `hive` repo in GitHub.

Youu can either edit wiki pages on Github directly or [locally by pushing changes to the hive.wiki repo](https://docs.github.com/en/communities/documenting-your-project-with-wikis/adding-or-editing-wiki-pages#adding-or-editing-wiki-pages-locally). For the latter, keep in mind that there is only a master branch (so no pull requests) and you can commit directly there. Refer to [the Github Docs](https://docs.github.com/en/communities/documenting-your-project-with-wikis/about-wikis) for how to setup, organise pages, add/edit pages, etc. 

## Main architecture

## Where to find what

## Visualizer and plots

- overview of class hierarchy
- how to add a new plot (hand drawn / OxyPlot)