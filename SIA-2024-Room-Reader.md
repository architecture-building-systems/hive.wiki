| Icon                                                        | Name                 | ID            | Category | Subcategory |
| ----------------------------------------------------------- | -------------------- | ------------- | -------- | ----------- |
| ![icon](images/feature-description/sia2024_room_reader.png) | SIA 2024 Room Reader | Sia2024Reader | [hive]   | Demand      |


## Description

Reads room values and properties from a SIA 2024 Json

## Inputs
| Name      | ID       | Description                                                                                                                              | Type    |
| --------- | -------- | ---------------------------------------------------------------------------------------------------------------------------------------- | ------- |
| Room Json | RoomJson | Room type according to sia2024. Should be a dictionary in json format containing all properties. Must comply to hive sia2024 json format | json    |
| Room Area | Area     | Room Area in mÃÂ². If no input is given, default values are taken from SIA2024:2015 (Json dictionary of the parameter above).             | float   |
| Month     | Month    | Calculation month, 1 - 12                                                                                                                | integer |
| Season    | Season   | Season, either 'winter' or 'summer'. Determines the room temperature setpoints of SIA 2024                                               | string  |


## Outputs
| Name                            | ID              | Description                                                                                                 | Type  |
| ------------------------------- | --------------- | ----------------------------------------------------------------------------------------------------------- | ----- |
| Time constant                   | ÃÂ [h]          | Zeitkonstante des GebÃÂ¤udes [h] - time constant, representing thermal latency of the zone                   | float |
| Temperature setpoint            | ÃÂ¸_i [ÃÂ°C]      | Raumlufttemperatur [ÃÂ°C] - temperature setpoint                                                             | float |
| Calculation period              | t [h]           | LÃÂ¤nge der Berechnungsperiode [h] - calculation period, representing usage of zone                          | float |
| Opaque envelope area            | A_op [m^2]      | AussenwandflÃÂ¤che (opak) [m^2] - oapque envelope surface area                                               | float |
| Window area                     | A_w [m^2]       | FensterflÃÂ¤che [m^2] - window surface area                                                                  | float |
| U value opaque                  | U_op [W/(m^2K)] | WÃÂ¤rmedurchgangskoeffizient Aussenwand [W/(m^2K)] - U value of opaque envelope surfaces                     | float |
| U value window                  | U_w [W/(m^2K)]  | WÃÂ¤rmedurchgangskoeffizient Fenster [W/(m^2K)] - U value of windows                                         | float |
| Volumetric air flow rate        | VÌ_e [m3/h]     | Aussenluft-Volumenstrom [m^3/h] - exterior volumetric air flow rate                                         | float |
| Infiltration                    | VÌ_inf [m^3/h]  | Aussenluft-Volumenstrom durch Infiltration [m^3/h] - volume air flow rate through infiltration              | float |
| Heat recovery                   | ÃÂ·_rec [-]      | Nutzungsgrad der WÃÂ¤rmerÃÂ¼ckgewinnung [-] - heat recovery                                                   | float |
| Occupation internal heat gains  | ÃÂ_P [W]        | WÃÂ¤rmeabgabe Personen [W] - internal heat gains from occupation                                             | float |
| Lighting internal heat gains    | ÃÂ_L [W]        | WÃÂ¤rmeabgabe Beleuchtung [W] - internal heat gains from lighting                                            | float |
| Equipment internal heat gains   | ÃÂ_G [W]        | WÃÂ¤rmeabgabe GerÃÂ¤te [W] - internal heat gains from equipment                                               | float |
| Occupation load hours           | t_P [h]         | Vollaststunden Personen [h] - occupation load hours                                                         | float |
| Lighting load hours             | t_L [h]         | Vollaststunden Beleuchtung [h] - lighting load hours                                                        | float |
| Equipment load hours            | t_A [h]         | Vollaststunden GerÃÂ¤te [h] - equipment load hours                                                           | float |
| g Value                         | g [-]           | g-Wert [-] - g-Value windows                                                                                | float |
| g Value with sunscreen          | g_total [-]     | g-Wert total [-] - g-Value total of windows including sunscreen                                             | float |
| Reduction factor of solar gains | f_sh [-]        | Reduktionsfaktor solare WÃÂ¤rmeeintrÃÂ¤ge [-] - reduction factor of solar gains (proxy for e.g. obstructions) | float |
| Shading setpoint                | G_T [W/m^2]     | Strahlungsleistung fuer Betaetigung Sonnenschutz [W/m^2] - shading setpoint for activating the sunscreen    | float |


## Example

TODO: find this component in an example file / create an example file

## See also

- TODO: link to similar / collaborating components

## Developer info

- Assembly: `Hive.Core.sia380.ghpy`
- Source: `src/Hive.Core/sia380/sia2024_room_reader.py`
