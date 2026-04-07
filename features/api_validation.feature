Feature: REST API Data Validation
  As a Data Quality Engineer
  I want to validate responses from public REST APIs
  So that data ingested into the DataLake meets quality standards

  Scenario: API endpoint returns successful response
    Given I send a GET request to "https://jsonplaceholder.typicode.com/users"
    Then the response status code should be 200

  Scenario: API response is a non-empty list
    Given I send a GET request to "https://jsonplaceholder.typicode.com/users"
    Then the response should be a non-empty list

  Scenario: API response contains required fields
    Given I send a GET request to "https://jsonplaceholder.typicode.com/users"
    Then each item in the response should contain the fields:
      | field    |
      | id       |
      | name     |
      | username |
      | email    |

  Scenario: API response field types are correct
    Given I send a GET request to "https://jsonplaceholder.typicode.com/users/1"
    Then the field "id" should be of type "int"
    And the field "name" should be of type "str"
    And the field "email" should be of type "str"

  Scenario: API handles invalid endpoint gracefully
    Given I send a GET request to "https://jsonplaceholder.typicode.com/users/9999"
    Then the response status code should be 404
