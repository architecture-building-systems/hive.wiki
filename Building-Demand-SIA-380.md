| Icon                                           | Name                    | ID     | Category | Subcategory |
| ---------------------------------------------- | ----------------------- | ------ | -------- | ----------- |
| ![icon](images/feature-description/sia380.png) | Building demand SIA 380 | Sia380 | [hive]   | Demand      |


## Description

Monthly heating, cooling and electricity demand calculation based on SIA 380

## Inputs
| Name                                     | ID                    | Description                                                                                                                                                                           | Type    |
| ---------------------------------------- | --------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- |
| Room properties                          | RoomProperties        | Room properties as json. Could be from SIA 2024, or custom. It needs to follow the hive sia2024-json syntax                                                                           | json    |
| Floor area                               | FloorArea             | Floor area of the zone in m^2.                                                                                                                                                        | float   |
| Monthly air temperature                  | T_e                   | Average monthly ambient air temperature in ÃÂ°C.                                                                                                                                       | float   |
| Monthly setpoints upper bounds           | SetpointsUB           | Monthly room temperature setpoints in ÃÂ°C (upper bound).                                                                                                                              | float   |
| Monthly setpoints lower bounds           | SetpointsLB           | Monthly room temperature setpoints in ÃÂ°C (lower bound).                                                                                                                              | float   |
| Envelope surface areas                   | SurfaceAreas          | Envelope surface areas of all external room surfaces in m^2.                                                                                                                          | float   |
| Envelope surface types                   | SurfaceTypes          | Envelope surface types of all external room surfaces. Either 'opaque' or 'transp'.                                                                                                    | string  |
| Monthly surface irradiation              | Q_s_tree              | Monthly surface irradiation per transparent surface. Grasshopper tree, with each branch representing a transparent surface and containing 8760 timeseries of solar irradiation in Wh. | generic |
| Monthly surface irradiation unobstructed | Q_s_tree_unobstructed | Monthly unobstructed surface irradiation per surface. This tree is used, if the obstructed data (parameter above) is null. Grasshopper tree, same as parameter above.                 | generic |
| G value                                  | gValue                | G value of windows                                                                                                                                                                    | float   |
| G value with sunscreen                   | gValueTotal           | G value total including sunscreen ('Sonnenschutz') of windows                                                                                                                         | float   |
| Setpoint sunscreen                       | SetpointSunscreen     | Shading setpoint for activating sunscreen of windows, in W/m^2                                                                                                                        | float   |
| Run obstructed solar simulation?         | RunObstructed?        | Boolean to indicate if an obstructed solar simulation is conducted. True if yes.                                                                                                      | float   |


## Outputs
| Name                                                     | ID             | Description                                                                                                                                                                       | Type  |
| -------------------------------------------------------- | -------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----- |
| Monthly heating demand                                   | Q_Heat         | Monthly heating loads of a zone in kWh.                                                                                                                                           | float |
| Monthly cooling demand                                   | Q_Cool         | Monthly cooling loads of a zone in kWh.                                                                                                                                           | float |
| Monthly electricity demand                               | Q_Elec         | Monthly electricity loads of a zone in kWh.                                                                                                                                       | float |
| Monthly transmission heat losses                         | Q_T            | Monthly transmission heat losses of a zone in kWh.                                                                                                                                | float |
| Monthly ventilation heat losses                          | Q_V            | Monthly ventilation heat losses of a zone in kWh.                                                                                                                                 | float |
| Monthly internal gains                                   | Q_i            | Monthly internal gains of a zone in kWh.                                                                                                                                          | float |
| Monthly solar gains                                      | Q_s            | Monthly solar gains of a zone in kWh.                                                                                                                                             | float |
| Monthly transmission heat losses of opaque surfaces      | Q_T_opaque     | Monthly transmission heat losses through opaque envelope surfaces in kWh                                                                                                          | float |
| Monthly transmission heat losses of transparent surfaces | Q_T_transp     | Monthly transmission heat losses through transparent envelope surfaces in kWh                                                                                                     | float |
| Monthly solar gains per transparent surface              | Q_s_per_window | Monthly solar gains per transparent surface (window). Grasshopper tree with each branch representing one window and containing a timeseries of monthly irradiation values in kWh. | float |


## Example

TODO: find this component in an example file / create an example file

## See also

- TODO: link to similar / collaborating components

## Developer info

- Assembly: `Hive.Core.sia380.ghpy`
- Source: `src/Hive.Core/sia380/sia380.py`
