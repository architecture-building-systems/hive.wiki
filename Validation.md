The typical Hive workflow has been compared to commonly used building simulation tool to assess how reliable it is.

## Monthly Loads

The monthly loads have been compared to a comparable EnergyPlus simulation (via the Honeybee plugin) and full SIA 380 demand calculation using [this tool](https://github.com/architecture-building-systems/sia_380-1-full_version) (currently A/S private repo)

The test case is a simple box of 5m x 5m x 3m simulated for monthly loads over year in the Zurich climate. See the grasshopper file for more details. Below are the results for the three differen simulators. Green = Hive, Blue = EnergyPlus / Honeybee, Red = SIA 380 tool.

![Monthly Loads Validation with EnergyPlus (via Honeybee) and Linus Walker's SIA 380 component](images/validation/monthly-loads-validation.png)

Setup:

- Hive v1.10.2
- Rhino v6
- Honeybee v0.0.63, Ladybug 0.0.66
- EnergyPlus v8.9
- SIA 380 Tool from [this commit](https://github.com/architecture-building-systems/sia_380-1-full_version/commit/8a26d794404b04c95872959df6fa4f9c2b811092) (currently A/S private repo)

Files ([mostly from this commit](https://github.com/architecture-building-systems/hive/tree/c1586c364cab2fb24426749db5fb1a108dc9f655)):

- [EnergyPlus IDF](https://github.com/architecture-building-systems/hive/blob/c1586c364cab2fb24426749db5fb1a108dc9f655/tests/Hive.Core/sia380/hourly_demand_shoebox_5x5x3.idf)
- [EPW](https://github.com/architecture-building-systems/hive/blob/c1586c364cab2fb24426749db5fb1a108dc9f655/tests/Hive.Core/sia380/A-S-SIA380-Data/Zurich-hour_historic.epw)
- [Grasshopper File](https://github.com/architecture-building-systems/hive/blob/c1586c364cab2fb24426749db5fb1a108dc9f655/tests/Hive.Core/sia380/hourly_demand_shoebox_5x5x3.gh)
- [SIA 380 Tool Input and Output Files](https://github.com/architecture-building-systems/hive/tree/c1586c364cab2fb24426749db5fb1a108dc9f655/tests/Hive.Core/sia380/A-S-SIA380-Data)

## Solar Potentials

The solar potentials have been validated with Daysim, Energyplus, and Radiance. Further information can be found in  [Waibel et. al., "Efficient time-resolved 3D solar potential modelling", *Solar Energy*, 2017](https://doi.org/10.1016/j.solener.2017.10.054).
