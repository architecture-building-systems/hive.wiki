# Overview

The workflow is described in terms of the components developed for each stage.

* **Set [simulation parameters](https://github.com/architecture-building-systems/hive/wiki/Simulation-Parameters)**
* **Add [elements](https://github.com/architecture-building-systems/hive/wiki/Elements)**
* **Build [zone](https://github.com/architecture-building-systems/hive/wiki/Zone)**
* **Set [internal gains](https://github.com/architecture-building-systems/hive/wiki/Internal-Gains)**
* **[Simulate](https://github.com/architecture-building-systems/hive/wiki/Simulate)**

# Feature Wishlist
 * [x] Faster Irradiation simulation in Ladybug
 * [ ] Results export component
 * [ ] Result visualisation (graphs) in Rhino
 * [ ] Automate the saving procedure for grasshopper userobjects (see Ladybug_Export Ladybug component)
 * [ ] Better connecion to dependent repositories (RC_BuildingSimulator and ASF_Control)

# New Developer Guide
For all future developers, here's [a handy set of tutorials to making Ladybug Components](https://www.youtube.com/playlist?list=PLkjfDmSc5Orxq-f_fbmu_HV4tE2ZPIdaC), by Mostapha Sadeghipour Roudsari. This approach is r Hive.

Developer wishlist:
 * Automatically detect changes to the main branch of RC_BuildingSimulator and update the BuildingPhysics, EmissionSystems and SupplySystems components.

-          Add ASF Design tool (Shading + PV) check with Joan.
-          Create new design cases (Amr)
-          Add Joan’s new radiation script

# Testing

* Check Inputs
  - [ ] _Check if incident irradiation corresponds to zone geometry_
  - [ ] _Check how solar gains are being calculated from incident irradiation_
  - [ ] _Check if Occupancy schedules and internal gains fall within a reasonable range_
  - [ ] _Check sensitivity of all inputs_

* Check results against Python model
  - [x] _Default building parameters should match those in Python model_ (the Grasshopper component includes the attribute g_windows.)
  - [x] _Replicate single-hour Python unit tests on GH model_
  - [ ] _Run simulation in Python using inputs from GH model. Assert results equal to grasshopper outputs_

* Usability
  - [ ] _Come up with use cases_
  - [ ] _Implement in assignment workflows_

# Feature Wishlist

# Python Compatibility
For maximum compatibility between the Python version and the RC tool, the classes for Building, Supply and emission systems each have their own component. When a new version of the building_physics.py, supply_system.py or emission_system.py is created, the code can be pasted in place of the old code in the corresponding Grasshopper user objects.
