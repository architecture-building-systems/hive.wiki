Return the indoor air temperature, heating and cooling energy the specified zone for the given outdoor temperature, solar and internal gains. Also simulates lighting load for the given illuminance profile. The initial mass needs to be specified.

There are currently two components:
* **Simulate hour**: Its main use is to replicate the python unit tests inside grasshopper. It is used in combination with the test master and slave components.
* **Simulate period**: Loops through lists of input data.