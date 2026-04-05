Feature: Dogs are friendly

    Background:
        Given a dog

    Scenario: Patting the dog
        When I pat the dog
        Then the dog wags its tail

    Scenario: Feeding the dog
        When I feed the dog
        Then the dog wags its tail