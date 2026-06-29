# menu_item.py - מחלקת פריט תפריט ותתי-מחלקות


class MenuItem:
    def __init__(self,name : str,price : float,description : str = ""):
        self._name  = name
        self.price = price
        self._description  = description

    # --- Properties ---
    
    @property
    def name(self) -> str:
        return self._name
    
    @property
    def price(self) -> float:
        return self._price
    
    @price.setter
    def price(self, value: float):
        if not value >= 0:
            raise ValueError("Price cannot be negative")
        self._price = value

    @property
    def description(self) -> str:
        return self._description
    
    @description.setter
    def description(self, value: str):
        self._description = value
    
    # --- Methods ---
    
    def get_category(self) -> str:
# gets overridden in children
        return "General"

    @staticmethod
    def format_price(price: float) -> str:
# returns formated price with dollar sign and 2 decimal points
        return f"${price:.2f}"

    # --- Magic Methods ---
    
    def __str__(self) -> str:
         #returns the name and formated price with the format price method
         return f" {self.name} - {MenuItem.format_price(self.price)}"

    def __repr__(self) -> str:
        return f"MenuItem(name='{self.name}' , price={self.price} , description='{self.description}')"
    
    def __eq__(self, other) -> bool:
#checks if self.name are equal
        if not isinstance(other, MenuItem):
            return False
        return self.name == other.name

class Appetizer(MenuItem):
    """
    מנה ראשונה - עם אפשרות להוסיף לחם.
    
    שדות מחלקה:
        _bread_inventory (dict): מילון {סוג_לחם: כמות} - משותף לכל המופעים
        BREAD_PRICE (float): מחיר תוספת לחם (קבוע: 5.0)
    
    שדות מופע:
        _selected_bread (str או None): סוג הלחם שנבחר
    """
    
    # משתני מחלקה
    _bread_inventory: dict = {"Pita":1}
    BREAD_PRICE: float = 5.0

    def __init__(self, name: str, price: float, description: str = ""):
        super().__init__(name, price, description)
        self._selected_bread = None

    # --- Properties ---
    
    @property
    def selected_bread(self) -> str|None:
        if not self._selected_bread:
            return None
        return self._selected_bread
    
    # --- Instance Methods ---
    
    def add_bread(self, bread_type: str) -> bool:
        """
        בחירת סוג לחם מהמלאי.
        
        דרישות:
        - לבדוק שסוג הלחם קיים במלאי וכמותו > 0
        - אם כן: לעדכן _selected_bread, להוריד 1 מהמלאי, להחזיר True
        - אם לא: להחזיר False

        Args:
            bread_type: סוג הלחם המבוקש
            
        Returns:
            True אם הצליח, False אחרת
        """
        if bread_type not in Appetizer._bread_inventory or Appetizer._bread_inventory[bread_type]<=0:
            return False
        Appetizer._bread_inventory[bread_type] -=1
        self._selected_bread = bread_type
        return True
    
    def remove_bread(self):
        """
        ביטול בחירת לחם.
        
        דרישות:
        - אם יש לחם נבחר: להחזיר 1 למלאי ולאפס את _selected_bread
        """
        if self._selected_bread:
            Appetizer._bread_inventory[self._selected_bread] += 1
            self._selected_bread = None

    def get_total_price(self) -> float:
        """
        מחזיר מחיר כולל לחם.
        
        Returns:
            מחיר + BREAD_PRICE אם נבחר לחם, אחרת רק המחיר
        """
        if not self._selected_bread:
            return self.price
        return self.price + Appetizer.BREAD_PRICE

    def get_category(self) -> str:
        """מחזיר 'Appetizers'"""
        return  'Appetizers'
    # --- Class Methods ---
    
    @classmethod
    def get_available_breads(cls) -> list:
        """
        מחזיר רשימת סוגי לחמים זמינים.
        
        Returns:
            רשימה של סוגי לחם שהכמות שלהם > 0
        """
        return [bread for bread, quantity in cls._bread_inventory.items() if quantity > 0]

    @classmethod
    def add_bread_to_inventory(cls, bread_type: str, quantity: int):
        """
        הוספת לחמים למלאי.
        
        דרישות:
        - אם סוג הלחם קיים: להוסיף לכמות הקיימת
        - אם לא קיים: להוסיף מפתח חדש עם הכמות
        
        Args:
            bread_type: סוג הלחם
            quantity: כמות להוספה
        """
        cls._bread_inventory[bread_type] = cls._bread_inventory.get(bread_type, 0) + quantity

    @classmethod
    def remove_bread_from_inventory(cls, bread_type: str, quantity: int) -> bool:
        """
        הורדת לחמים מהמלאי.
        
        דרישות:
        - לבדוק שיש מספיק במלאי
        - אם כן: להוריד ולהחזיר True
        - אם לא: להחזיר False
        
        Returns:
            True אם הצליח, False אחרת
        """
        if not cls._bread_inventory[bread_type]:
            return False
        cls._bread_inventory[bread_type] -= quantity
        return True
    
    @classmethod
    def get_bread_quantity(cls, bread_type: str) -> int:
        """
        מחזיר כמות מסוג לחם מסוים.
        
        Returns:
            הכמות במלאי, או 0 אם לא קיים
        """
        return cls._bread_inventory.get(bread_type, 0)

    @classmethod
    def get_bread_inventory(cls) -> dict:
        """מחזיר עותק של מילון המלאי"""

        return cls._bread_inventory

    # --- Magic Methods ---
    
    def __str__(self) -> str:
        """
        ייצוג מחרוזת כולל פרטי לחם.
        
        Returns:
            "name - $price" או "name - $price (with bread_type +$5.00)"
        """
        if not self._selected_bread:
            return f" {self.name} - {MenuItem.format_price(self.price)}"
        return  f" {self.name} - {MenuItem.format_price(self.price)} (with {self._selected_bread} +$5.00)"

class MainCourse(MenuItem):
    """
    מנה עיקרית - עם בחירת תוספת.
    
    שדות מחלקה:
        _side_options (list): רשימת תוספות אפשריות
    
    שדות מופע:
        _selected_side (str או None): התוספת שנבחרה
    """
    
    _side_options: list = []
    
    def __init__(self, name: str, price: float, description: str = ""):
        """
        אתחול מנה עיקרית.
        
        דרישות:
        - לקרוא ל-__init__ של מחלקת האב
        - לאתחל _selected_side ל-None
        """
        super().__init__(name, price, description)
        self._selected_side = None
    
    @property
    def selected_side(self) -> str | None:
        """מחזיר את התוספת שנבחרה (או None)"""
        return self._selected_side or None

    def select_side(self, side: str) -> bool:
        """
        בחירת תוספת.
        
        דרישות:
        - לבדוק שהתוספת קיימת ברשימת האפשרויות
        - אם כן: לעדכן _selected_side ולהחזיר True
        - אם לא: להחזיר False
        """
        if side not in MainCourse._side_options:
            return False
        self._selected_side = side
        return True
    
    def get_category(self) -> str:
        """מחזיר 'Main Courses'"""
        return 'Main Courses'
    
    @classmethod
    def get_side_options(cls) -> list:
        """מחזיר עותק של רשימת התוספות"""
        return cls._side_options
    
    @classmethod
    def add_side_option(cls, side: str):
        """
        הוספת תוספת חדשה לרשימה.
        
        דרישות:
        - להוסיף רק אם לא קיימת כבר
        """
        if side not in cls._side_options:
            cls._side_options.append(side)

    @classmethod
    def remove_side_option(cls, side: str):
        """הסרת תוספת מהרשימה (אם קיימת)"""
        if side in cls._side_options:
            cls._side_options.remove(side)

    def __str__(self) -> str:
        """
        ייצוג מחרוזת כולל תוספת.
        
        Returns:
            "name - $price" או "name - $price (with side)"
        """
        if not self._side_options:
            return f" {self.name} - {MenuItem.format_price(self.price)}"
        return f" {self.name} - {MenuItem.format_price(self.price)} (with {self._side_options})"


class Dessert(MenuItem):
    """
    קינוח - עם אפשרות לסימון ללא סוכר.
    
    שדות מופע:
        _is_sugar_free (bool): האם ללא סוכר
    """
    
    def __init__(self, name: str, price: float, description: str = "", is_sugar_free: bool = False):
        """
        אתחול קינוח.
        
        - לקרוא ל-__init__ של מחלקת האב
        - לשמור את is_sugar_free ב-_is_sugar_free
        """
        super().__init__(name, price, description)
        self._is_sugar_free = is_sugar_free
    
    @property
    def is_sugar_free(self) -> bool:
        """מחזיר האם הקינוח ללא סוכר"""
        return self._is_sugar_free
    
    def get_category(self) -> str:
        """מחזיר 'Desserts'"""
        return 'Desserts'
    
    def __str__(self) -> str:
        """
        ייצוג מחרוזת.
        
        Returns:
            "name - $price" או "name - $price (sugar-free)"
        """
        if not self._is_sugar_free:
            return f" {self.name} - {MenuItem.format_price(self.price)}"
        return  f" {self.name} - {MenuItem.format_price(self.price)} (sugar-free)"

class Beverage(MenuItem):
    """
    משקה - עם גודל ומצב חם/קר.
    
    שדות מחלקה:
        SIZES (list): גדלים אפשריים ["S", "M", "L"]
    
    שדות מופע:
        _size (str): גודל המשקה
        _is_cold (bool): האם קר
    """
    
    SIZES = ["S", "M", "L"]
    
    def __init__(self, name: str, price: float, description: str = "", size: str = "M", is_cold: bool = True):
        """
        אתחול משקה.
        
        דרישות:
        - לקרוא ל-__init__ של מחלקת האב
        - להשתמש ב-setter של size (לולידציה)
        - לשמור את is_cold ב-_is_cold
        """
        super().__init__(name, price, description)
        self._size = size
        self._is_cold = is_cold
    
    @property
    def size(self) -> str:
        """מחזיר את גודל המשקה"""
        return self._size
    
    @size.setter
    def size(self, value: str):
        """
        קובע את גודל המשקה.
        
        דרישות:
        - אם הגודל לא ברשימת SIZES, להעלות ValueError עם הודעה "Size must be one of: ['S', 'M', 'L']"
        """
        if value not in Beverage.SIZES:
            raise ValueError ("Size must be one of: ['S', 'M', 'L']" )
        self._size = value

    
    @property
    def is_cold(self) -> bool:
        """מחזיר האם המשקה קר"""
        return self._is_cold

    def get_category(self) -> str:
        """מחזיר 'Beverages'"""
        return 'Beverages'

    @staticmethod
    def get_size_multiplier(size: str) -> float:
        """
        מחזיר מכפיל מחיר לפי גודל.
        
        Returns:
            S -> 0.8, M -> 1.0, L -> 1.3
        """
        if size == "S" :
            return 0.8
        elif size == "M":
            return 1.0
        else:
            return 1.3

    def get_total_price(self) -> float:
        """
        מחזיר מחיר לפי גודל.
        
        Returns:
            מחיר בסיס כפול מכפיל הגודל
        """
        return self._price * self.get_size_multiplier(self._size)

    def __str__(self) -> str:
        """
        ייצוג מחרוזת כולל גודל וטמפרטורה.
        
        Returns:
            "name (size, cold/hot) - $price"
        """
        temperature = "hot"
        if not self._is_cold:
            temperature = "cold"
        return f"{self.name} ({self._size},{temperature}) - {MenuItem.format_price(self.price)} "