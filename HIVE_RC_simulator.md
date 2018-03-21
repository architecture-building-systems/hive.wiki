# Overview

The workflow is described in terms of the components developed for each stage.

* **Set [simulation parameters](https://github.com/architecture-building-systems/hive/wiki/Simulation-Parameters)**
* **Add [elements](https://github.com/architecture-building-systems/hive/wiki/Elements-and-Solar-Calculations)**
* **Build [zone](https://github.com/architecture-building-systems/hive/wiki/Zone)**
* **Set [internal gains](https://github.com/architecture-building-systems/hive/wiki/Internal-Gains)**
* **[Simulate](https://github.com/architecture-building-systems/hive/wiki/Simulate)**

# To-do list (in order of priority)

 * [ ] Automate the saving procedure for grasshopper userobjects (see Ladybug_Export Ladybug component)
 * [ ] Implement self-shading for shade geometry, which outputs an incident irradiation value.
 * [ ] Update radiation calculations from Joan's code
 * [ ] Create an 'Export results' component
 * [ ] Result visualisation (graphs) in Rhino
 * [ ] Better link with dependent repositories (RC_BuildingSimulator and ASF_Control). Update notifications or something.
 * [ ] Develop the lighting calculations
 * [ ] Add adaptive thermal comfort
 * [ ] Improve system definitions (scope for semester project or thesis)
 * ~~[x] Native irradiation calculations~~

# Testing
* Irradiation
  - [ ] _Check sun position calculations against Ladybug_
  - [ ] _Test shadow geometry for all hours_ 
  - [ ] _Test solar gains irradiation against ladybug_
  - [ ] _Check if incident irradiation corresponds to zone geometry_
  - [ ] _Check how solar gains are being calculated from incident irradiation_
  - [ ] _Test polysurface window vs surface window, and multiple shading geometries_

* Internal gains
  - [ ] _Check if Occupancy schedules and internal gains fall within a reasonable range_
  - [ ] _Check sensitivity of all inputs_

* Check results against Python model
  - [x] _Default building parameters should match those in Python model_ (the Grasshopper component includes the attribute g_windows.)
  - [x] _Replicate single-hour Python unit tests on GH model_
  - [ ] _Run simulation in Python using inputs from GH model. Assert results equal to grasshopper outputs_

# Use Cases
  - [ ] _Come up with use cases_
  - [ ] _Implement in assignment workflows_

# New Developer Guide
For all future developers, here's [a handy set of tutorials to making Ladybug Components](https://www.youtube.com/playlist?list=PLkjfDmSc5Orxq-f_fbmu_HV4tE2ZPIdaC), by Mostapha Sadeghipour Roudsari. This approach is r Hive.

# Python Compatibility
For maximum compatibility between the Python version and the RC tool, the classes for Building, Supply and emission systems each have their own component. When a new version of the building_physics.py, supply_system.py or emission_system.py is created, the code can be pasted in place of the old code in the corresponding Grasshopper user objects.
