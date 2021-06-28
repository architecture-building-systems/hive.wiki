## Building from source

Use `setup\build.cmd` to build everything and create the installer. It builds:
- `src\Hive.Core`
- `src\Hive.IO`
- creates `setup\Setup_Hive.exe` 
- docs for `Hive.Core` into `hive.wiki` (you still need to manually push `hive.wiki`, as this is not part of the regular `hive` repo in GitHub desktop. https://docs.github.com/en/communities/documenting-your-project-with-wikis/adding-or-editing-wiki-pages) 

Also, if new `Hive.Core` components are added, they need to be specified in the `build.cmd`

## Main architecture

## Where to find what

## Visualizer and plots

- overview of class hierarchy
- how to add a new plot (hand drawn / OxyPlot)