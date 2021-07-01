## Building from source

### Dependencies

Rhino / Grasshopper (at least v6)
- We need the RhinoCommon.dll and Grasshopper.dll

Hive.Core:
- Python 2.7
- IronPython 2.7.8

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

Setup (see the [dedicated readme](https://github.com/architecture-building-systems/hive/blob/master/setup/readme.md)):
- MSBuild (installed with Visual Studio, assumes v2019 Community)
- [Honey Badger](https://github.com/architecture-building-systems/honey-badger)
  - honey-badger-runtime.dll is included here and can be [downloaded from here](https://github.com/architecture-building-systems/honey-badger/blob/master/honey-badger-runtime/bin/honey-badger-runtime.dll)
- [IronPython 2.7.8](https://github.com/IronLanguages/ironpython2/releases/tag/ipy-2.7.8) (standalone installation, v2.7.8 for Rhino 6 / 7 compatibility, see honey badger repo readme for details)
- [NSIS](https://nsis.sourceforge.io/Download)
- [Solar model](https://github.com/christophwaibel/GH_Solar_V2) (the `dll` and `gha` are already deposited here in Hive, but the repo is where you could get the newest version)

### Source code (`hive`)

Use `setup\build.cmd` to build everything and create the installer. It builds:
- `src\Hive.Core`
- `src\Hive.IO`
- creates `setup\Setup_Hive.exe` 
- docs for `Hive.Core` into `hive.wiki` (assumes hive.wiki repo is in the same location as hive repo!)

Also, if new `Hive.Core` components are added, they need to be specified in the `build.cmd`

### Wiki (`hive.wiki`)

The wiki is part of a separate repo called `hive.wiki`, as this is not part of the regular `hive` repo in GitHub.

Youu can either edit wiki pages on Github directly or [locally by pushing changes to the hive.wiki repo](https://docs.github.com/en/communities/documenting-your-project-with-wikis/adding-or-editing-wiki-pages#adding-or-editing-wiki-pages-locally). For the latter, keep in mind that there is only a master branch (so no pull requests) and you can commit directly there. Refer to [the Github Docs](https://docs.github.com/en/communities/documenting-your-project-with-wikis/about-wikis) for how to setup, organise pages, add/edit pages, etc. 

## Main architecture

## Where to find what

## Visualizer and plots

- overview of class hierarchy
- how to add a new plot (hand drawn / OxyPlot)