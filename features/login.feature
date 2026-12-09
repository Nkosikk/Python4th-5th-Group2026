Feature: Login
  As a registered user
  I want to log in to the Ndosi website
  So that I can access my dashboard

  Scenario: Successful login
    Given I am on the Ndosi website
    When I open the login form
    And I enter my valid credentials
    And I submit the login form
    Then I should see the dashboard welcome message
