The typical Hive workflow has been compared to commonly used building simulation tool to assess how reliable it is.

## Monthly Loads v1: Hive, EnergyPlus, Sia380/1

The monthly loads have been compared to a comparable EnergyPlus simulation (via the Honeybee plugin) and full SIA 380 demand calculation using [this tool](https://github.com/architecture-building-systems/sia_380-1-full_version).

The test case is a simple box of 5m x 5m x 3m simulated for monthly loads over year in the Zurich climate. See the grasshopper file for more details. Below are the results for the three differen simulators. Green = Hive, Blue = EnergyPlus / Honeybee, Red = SIA 380 tool.

Thanks Maxence Ryan ([@maxenceryan](https://github.com/maxenceryan)) for this study!

![Monthly Loads Validation with EnergyPlus (via Honeybee) and Linus Walker's SIA 380 component](images/validation/monthly-loads-validation.png)

Setup:

- Hive v1.10.2
- Rhino v6
- Honeybee v0.0.63, Ladybug 0.0.66
- EnergyPlus v8.9
- SIA 380 Tool from [this commit](https://github.com/architecture-building-systems/sia_380-1-full_version/commit/8a26d794404b04c95872959df6fa4f9c2b811092) 

Files ([mostly from this commit](https://github.com/architecture-building-systems/hive/tree/c1586c364cab2fb24426749db5fb1a108dc9f655)):

- [EnergyPlus IDF](https://github.com/architecture-building-systems/hive/blob/c1586c364cab2fb24426749db5fb1a108dc9f655/tests/Hive.Core/sia380/hourly_demand_shoebox_5x5x3.idf)
- [EPW](https://github.com/architecture-building-systems/hive/blob/c1586c364cab2fb24426749db5fb1a108dc9f655/tests/Hive.Core/sia380/A-S-SIA380-Data/Zurich-hour_historic.epw)
- [Grasshopper File](https://github.com/architecture-building-systems/hive/blob/c1586c364cab2fb24426749db5fb1a108dc9f655/tests/Hive.Core/sia380/hourly_demand_shoebox_5x5x3.gh)
- [SIA 380 Tool Input and Output Files](https://github.com/architecture-building-systems/hive/tree/c1586c364cab2fb24426749db5fb1a108dc9f655/tests/Hive.Core/sia380/A-S-SIA380-Data)

## Monthly Loads v2: Hive, Bombyx, Sia380/1

Monthly heating loads from Hive 1.16 have been compared to [Bombyx 2.0.8](https://www.food4rhino.com/en/app/bombyx) and a custom ghpython script based on the SIA380/1 norm (not the same sia380 code as in the validation above!). We can see that something is off in that Bombyx version.

![image](https://user-images.githubusercontent.com/21927657/213534629-2ea4244e-0504-475d-9fc3-c8a6259f140c.png)

[Files in this commit](https://github.com/architecture-building-systems/hive/tree/eb859af68f5554f8f37a04bbd49a71b634ca7e24)
- [Rhino 3d file](https://github.com/architecture-building-systems/hive/blob/eb859af68f5554f8f37a04bbd49a71b634ca7e24/tests/BombyxComparison/Validation & Comparison.3dm)
- [Grasshopper file](tests/BombyxComparison/Validation & Comparison.gh)

Thanks Pedram Mirabian ([@pedrammrbn](https://github.com/pedrammrbn)) for this study! 

## Solar Potentials

The solar potentials have been validated with Daysim, Energyplus, and Radiance. Further information can be found in  [Waibel et. al., "Efficient time-resolved 3D solar potential modelling", *Solar Energy*, 2017](https://doi.org/10.1016/j.solener.2017.10.054). The solar model repo can be [found here](https://github.com/christophwaibel/gh_solar_v2).
