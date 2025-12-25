#!/usr/bin/env python3
"""
Simple dice roller - roll any number of dice with any number of sides
"""

import random
import sys

def roll_dice(num_dice, num_sides):
    """Roll dice and return results"""
    rolls = [random.randint(1, num_sides) for _ in range(num_dice)]
    return rolls

def main():
    print("🎲 Dice Roller 🎲\n")

    # Get user input
    try:
        num_dice = int(input("How many dice? "))
        num_sides = int(input("How many sides per die? "))

        if num_dice < 1 or num_sides < 2:
            print("Come on, be reasonable!")
            return

        # Roll the dice
        results = roll_dice(num_dice, num_sides)

        # Show results
        print(f"\nRolling {num_dice}d{num_sides}...")
        print(f"Results: {results}")
        print(f"Total: {sum(results)}")

        if num_dice > 1:
            print(f"Average: {sum(results)/len(results):.1f}")

    except ValueError:
        print("Please enter valid numbers!")
    except KeyboardInterrupt:
        print("\n\nThanks for playing!")

if __name__ == "__main__":
    main()
