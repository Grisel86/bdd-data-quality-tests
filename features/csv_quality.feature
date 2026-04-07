Feature: CSV Data Quality Validation
  As a Data Quality Engineer
  I want to validate the structure and integrity of CSV datasets
  So that downstream consumers receive clean and reliable data

  Background:
    Given I load the CSV file "data/sample_dengue.csv"

  Scenario: CSV file has expected columns
    Then the dataset should contain the following columns:
      | column_name              |
      | departamento_id          |
      | departamento_nombre      |
      | provincia_id             |
      | provincia_nombre         |
      | ano                      |
      | semanas_epidemiologicas  |
      | evento_nombre            |
      | grupo_edad_id            |
      | grupo_edad_desc          |
      | cantidad_casos           |

  Scenario: Dataset is not empty
    Then the dataset should have more than 0 rows

  Scenario: No fully duplicated rows beyond threshold
    Then the percentage of duplicated rows should be less than 15

  Scenario: Critical columns have no null values
    Then the column "provincia_nombre" should have no null values
    And the column "evento_nombre" should have no null values
    And the column "ano" should have no null values

  Scenario: Null percentage in optional columns is within tolerance
    Then the column "grupo_edad_desc" should have less than 20 percent nulls

  Scenario: Numeric column has valid data type
    Then the column "cantidad_casos" should be numeric
    And the column "ano" should be numeric
    And the column "semanas_epidemiologicas" should be numeric

  Scenario: Year values are within expected range
    Then the column "ano" should have values between 2015 and 2026

  Scenario: Epidemiological weeks are within valid range
    Then the column "semanas_epidemiologicas" should have values between 1 and 53

  Scenario: Event names match expected categories
    Then the column "evento_nombre" should only contain:
      | value                          |
      | Dengue                         |
      | Enfermedad por Virus del Zika  |
