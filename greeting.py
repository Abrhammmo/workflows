"""A simple greeting module."""


def greet(name: str) -> str:
    """Return a greeting message for the given name.
    
    Args:
        name: The name to greet.
        
    Returns:
        A greeting string.
    """
    return f"Hello, {name}!"


def main() -> None:
    """Main entry point."""
    message = greet("World")
    print(message)


if __name__ == "__main__":
    main()
