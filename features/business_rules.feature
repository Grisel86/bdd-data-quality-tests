Feature: Business Rule Validation
  As a Data Quality Engineer
  I want to verify that data complies with domain-specific business rules
  So that analytical outputs and dashboards are accurate

  Background:
    Given I load the CSV file "data/sample_dengue.csv"

  Scenario: Case counts should not be negative
    Then all values in column "cantidad_casos" should be greater than or equal to 0

  Scenario: Known provinces should not include DESCONOCIDA for analysis
    Then the column "provincia_nombre" should contain the value "DESCONOCIDA"
    And the total rows with "provincia_nombre" equal to "DESCONOCIDA" should be less than 10 percent

  Scenario: Each province-year-week combination has at least one record
    Then there should be no orphan provinces without case data
