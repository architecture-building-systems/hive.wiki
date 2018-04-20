# Overview

The workflow is described in terms of the components developed for each stage.

* **[Set simulation parameters](https://github.com/architecture-building-systems/hive/wiki/Simulation-Parameters)**
* **[Add elements](https://github.com/architecture-building-systems/hive/wiki/Elements-and-Solar-Calculations)**
* **[Build zone](https://github.com/architecture-building-systems/hive/wiki/Zone)**
* **[Set internal gains](https://github.com/architecture-building-systems/hive/wiki/Internal-Gains)**
* **[Simulate](https://github.com/architecture-building-systems/hive/wiki/Simulate)**

# Use Cases
 1. **Shading design for a specific window**
Directly visualise the effect of window shading on energy demand. Shading geometry can be rapidly optimized to minimize enregy consumption. There is a lot of potential: PV shading, dynamic shading, adding cost functions to shading elements, etc.

 2. **Overall window layout for a building**
Calculate the ideal window/wall ratio for a building for diferent window types, by minimizing the energy demand. Explore the tradeoff between higher thermal losses and solar gains.

 3. **Model adjacent unconditioned spaces**
When simulating single zone models, the temperatures in adjacent unconditioned spaces need to be assumed or calculated to calculate the conductivity reduction factors on elements separating them from conditioned spaces. Rapidly modelling the adjacent unconditioned spaces in Grasshopper could provide more accurate estimates of boundary conditions, possibly reducing modeling error. This hypothesis needs to be tested.

 4. **Design passive and active shading**
Based on the Energie & Klimasysteme coursework

# Tests
  - [x] _Replicate Python unit tests for the single-hour model_

GHPython does not seem to support unittests, so a 'master' and 'slave' system was devised to run various scenarios. The values in the tests are exactly the same as in the [python-based tests](https://github.com/architecture-building-systems/RC_BuildingSimulator/blob/master/rc_simulator/tests/testRCmodel.py). Rather than fitting each test in a function, a set of dictionaries are created with test parameters and expected results. To add new tests, simply modify the dictionaries in the **test master** component.

* Irradiation checks:
  - [ ] _Sun position calculations relative to Ladybug value_
  - [ ] _Shadow geometry for all hours_ 
  - [ ] _Irradiation on shaded window relative to ladybug values_
  - [ ] _incident irradiation corresponds to zone geometry_
  - [ ] _Check how solar gains are being calculated from incident irradiation_
  - [ ] _polysurface inputs for window_
  - [ ] _multiple shading input_ 
  - [ ] _multiple orientations_

* Internal gains
  - [ ] _Check if occupancy schedules and internal gains fall within a reasonable range_
  - [ ] _Check sensitivity of all inputs_

* Global checks
  - [ ] _Export inputs and results into Python and run a unit test asserting equal results._
This requires the development of a quick results export model, which is in the to do list.

# New Developer Guide
For all future developers, here's [a handy set of tutorials to making Ladybug Components](https://www.youtube.com/playlist?list=PLkjfDmSc5Orxq-f_fbmu_HV4tE2ZPIdaC), by Mostapha Sadeghipour Roudsari. This approach is r Hive.

# Python Compatibility
For maximum compatibility between the Python version and the RC tool, the classes for Building, Supply and emission systems each have their own component. When a new version of the building_physics.py, supply_system.py or emission_system.py is created, the code can be pasted in place of the old code in the corresponding Grasshopper user objects.
