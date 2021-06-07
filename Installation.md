Installing Hive is relatively straight forward:

- make sure you have the prerequisites (e.g. Rhino 6) installed

- run the installer

- (alternatively: perform a manual installation)

## Prerequisites

- Windows 10: As of this writing, running Hive requires Rhino 6 for Windows

- Install Rhino 6: Since Hive is a plugin for Rhino 6 Grasshopper, you'll need Rhino 6 installed
  
  - NOTE: Issue [#513]([Update to rhino 7 · Issue #513 · architecture-building-systems/hive · GitHub](https://github.com/architecture-building-systems/hive/issues/513)) addresses an update for Rhino 7 but has not yet been scheduled

## Installation using the installer

You can find the latest installer on the [releases page]([Releases · architecture-building-systems/hive · GitHub](https://github.com/architecture-building-systems/hive/releases)). Each release should have an attached installer in the Assets section. Example: `Setup_Hive_v1.5.0.exe`. 

Make sure you close Rhino for the installation, especially if you have a previous version of Hive installed.

Download the installer and run it. Follow the steps in the wizard:

![Hive License Agreement](images/Installation/hive-setup-license-agreement.png)

You need to agree to the terms of the GNU General Public License (GPL 3).

![Choose Install Location](images/Installation/hive-setup-install-dir.png)

Choose the location to install to. Note that this should be the Grasshopper Libraries folder for your Grasshopper installation. The default value shown should be the right one for most systems. Ask your system administrator if you need to specify another location.

![Choose Components](images/Installation/hive-setup-choose-components.png)

Click "Install" to beginn installation.

![Installation Complete](images/Installation/hive-setup-installation-complete.png)

Click "Close" to end the installation. Hive should be present in the Grasshopper ribbon with the name "[hive]".

## Manual installation

to do

## Installation not working?

- Make sure you have Rhino 6.0 or higher. 
- Also, Hive needs to be running from a Windows OS. Should you have a Mac, you need to run Rhino and Hive via a virtual machine, such as “Parallels” or “VMWare”. I believe, in this case you need to restart your Mac after the installation.
- If you’re running on a Windows OS and the installation did not work, try the following: Navigate to your Rhino Grasshopper components folder by entering “Grasshopper folder”, followed by “components” into your Rhino command line and the correct folder will open up. If you find "Hive.Core" and "Hive.IO" files in that folder, the installation was successful. If you still can't use the Hive components, however, check on each of these .gha and .dll files with a right-click if they are locked. Make sure to add a tick on the tick-box “trust file” (or similar).
If it still does not work, please contact us via e-mail (waibel@arch.ethz.ch).
