"""Menu engineering: popularity vs contribution margin."""
from dataclasses import dataclass

@dataclass
class Dish:
    name: str
    price: float
    ingredient_cost: float
    units_sold: int
    @property
    def food_cost_percent(self): return self.ingredient_cost / self.price * 100
    @property
    def margin(self): return self.price - self.ingredient_cost
    @property
    def total_margin(self): return self.margin * self.units_sold

def classify(dishes):
    avg_units = sum(d.units_sold for d in dishes) / len(dishes)
    avg_margin = sum(d.margin for d in dishes) / len(dishes)
    result = {}
    for dish in dishes:
        popular = dish.units_sold >= avg_units; profitable = dish.margin >= avg_margin
        label = ("Star" if popular and profitable else
                 "Plowhorse" if popular else
                 "Puzzle" if profitable else "Dog")
        result[dish.name] = label
    return result, avg_units, avg_margin

def price_for_target_cost(dish, target_percent=30.0):
    return dish.ingredient_cost / (target_percent / 100)

def summary(dishes):
    revenue = sum(d.price * d.units_sold for d in dishes)
    food_cost = sum(d.ingredient_cost * d.units_sold for d in dishes)
    return {"revenue": revenue, "food_cost": food_cost,
            "overall_food_cost_percent": food_cost / revenue * 100,
            "gross_margin": revenue - food_cost}

def actions(label):
    return {"Star": "Protect quality, feature prominently.",
            "Plowhorse": "Trim cost or nudge price up carefully.",
            "Puzzle": "Promote, rename, or bundle to lift sales.",
            "Dog": "Rework recipe or remove from menu."}[label]

def demo():
    dishes = [Dish("Butter Chicken", 420, 150, 900), Dish("Paneer Tikka", 340, 110, 650),
              Dish("Dal Tadka", 240, 55, 800), Dish("Biryani", 380, 130, 1100),
              Dish("Truffle Pasta", 650, 300, 180), Dish("Garden Salad", 220, 60, 150),
              Dish("Cold Coffee", 199, 45, 700), Dish("Quinoa Bowl", 450, 210, 90)]
    labels, avg_units, avg_margin = classify(dishes); totals = summary(dishes)
    print("=== Menu Engineering Analyzer ===")
    print(f"Avg units {avg_units:.0f}, avg margin Rs {avg_margin:.0f}, "
          f"overall food cost {totals['overall_food_cost_percent']:.1f}%")
    for dish in sorted(dishes, key=lambda d: -d.total_margin):
        print(f"{dish.name}: food cost {dish.food_cost_percent:.0f}%, margin Rs {dish.margin:.0f}, "
              f"sold {dish.units_sold} -> {labels[dish.name]}. {actions(labels[dish.name])}")
    pasta = dishes[4]
    print(f"Truffle Pasta price for 30% food cost: Rs {price_for_target_cost(pasta):.0f} "
          f"(now Rs {pasta.price})")

if __name__ == "__main__":
    demo()


# ---------------------------------------------------------------------------
# Practical checklist and reporting helpers
# ---------------------------------------------------------------------------
CHECKLIST = [
    "Weigh ingredients; do not guess costs",
    "Reprice when input costs jump",
    "Train staff to suggest Stars and Puzzles",
    "Track wastage separately from food cost",
    "Review menu every quarter",
]

def print_checklist():
    """Print the practical checklist for this tool."""
    print("\nPractical checklist:")
    for index, item in enumerate(CHECKLIST, start=1):
        print(f"  {index}. {item}")

def checklist_progress(done_indexes):
    """Return completion percentage for checklist items marked done."""
    if not CHECKLIST:
        return 100.0
    done = {i for i in done_indexes if 1 <= i <= len(CHECKLIST)}
    return len(done) / len(CHECKLIST) * 100

def validate_positive(label, value):
    """Shared validation helper for future extensions of this tool."""
    if value is None or value <= 0:
        raise ValueError(f"{label} must be positive")
    return value

if __name__ == "__main__":
    print_checklist()
    print(f"Checklist progress (first 2 done): {checklist_progress([1, 2]):.0f}%")
