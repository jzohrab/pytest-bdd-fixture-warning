from pytest_bdd import given, when, then, parsers

@given("a dog")
def make_dog():
    # woof
    pass

@when(parsers.parse("I {action} the dog"))
def do_action(action):
    # woof woof
    pass

@then("the dog wags its tail")
def then_wagging():
    # wag wag
    pass
