python_language = {
    "1_basics": {
        "1_variables": {
            "assignment": "x = 5",
            "multiple_assignment": "x, y = 1, 2",
            "dynamic_typing": "x = 5; x = 'hello' # No type declaration"
        },
        "2_data_types": {
            "numbers": {"int": "x = 10", "float": "y = 3.14", "complex": "z = 2+3j"},
            "strings": {"basic": "s = 'hello'", "multiline": "s = '''hello\nworld'''", "f_strings": "f'Value: {variable}'"},
            "booleans": {"true": "True", "false": "False", "operations": "and, or, not"},
            "none": "null_value = None"
        },
        "3_operators": {
            "arithmetic": {"add": "+", "subtract": "-", "multiply": "*", "divide": "/", "power": "**", "modulo": "%"},
            "comparison": {"equal": "==", "not_equal": "!=", "greater": ">", "less": "<", "greater_equal": ">=", "less_equal": "<="},
            "logical": {"and": "and", "or": "or", "not": "not"},
            "assignment": {"basic": "=", "add_assign": "+=", "sub_assign": "-=", "mult_assign": "*="},
            "membership": {"in": "x in [1,2,3]", "not_in": "x not in [1,2,3]"},
            "identity": {"is": "x is y", "is_not": "x is not y"}
        }
    },
    
    "2_control_flow": {
        "1_conditionals": {
            "if": "if condition:\n    # code",
            "if_else": "if condition:\n    # code\nelse:\n    # code",
            "if_elif_else": "if cond1:\n    # code\nelif cond2:\n    # code\nelse:\n    # code",
            "ternary": "x if condition else y",
            "match_case": "match value:\n    case pattern:\n        # code"
        },
        "2_loops": {
            "for_loop": "for item in iterable:\n    # code",
            "while_loop": "while condition:\n    # code",
            "loop_control": {
                "break": "break  # exit loop",
                "continue": "continue  # skip to next iteration",
                "pass": "pass  # do nothing placeholder",
                "else_clause": "for x in items:\n    # code\nelse:\n    # executed if no break"
            },
            "enumerate": "for index, value in enumerate(items):",
            "zip": "for a, b in zip(list1, list2):"
        }
    },
    
    "3_data_structures": {
        "1_lists": {
            "creation": "[1, 2, 3] or list((1, 2, 3))",
            "methods": {
                "append": "lst.append(x)",
                "extend": "lst.extend([x, y])",
                "insert": "lst.insert(index, x)",
                "remove": "lst.remove(x)",
                "pop": "lst.pop() or lst.pop(index)",
                "sort": "lst.sort()",
                "reverse": "lst.reverse()",
                "index": "lst.index(x)",
                "count": "lst.count(x)"
            },
            "slicing": "lst[start:stop:step]",
            "comprehension": "[x*2 for x in lst if x > 0]"
        },
        "2_tuples": {
            "creation": "(1, 2, 3) or tuple([1, 2, 3])",
            "immutable": "Cannot modify after creation",
            "unpacking": "a, b, c = my_tuple"
        },
        "3_dictionaries": {
            "creation": "{'key': 'value'} or dict(key='value')",
            "methods": {
                "get": "d.get(key, default)",
                "keys": "d.keys()",
                "values": "d.values()",
                "items": "d.items()",
                "update": "d.update(other_dict)",
                "pop": "d.pop(key)",
                "setdefault": "d.setdefault(key, default)"
            },
            "comprehension": "{k: v*2 for k, v in d.items() if v > 0}"
        },
        "4_sets": {
            "creation": "{1, 2, 3} or set([1, 2, 3])",
            "methods": {
                "add": "s.add(x)",
                "remove": "s.remove(x)",
                "discard": "s.discard(x)",
                "union": "s1 | s2 or s1.union(s2)",
                "intersection": "s1 & s2 or s1.intersection(s2)",
                "difference": "s1 - s2 or s1.difference(s2)"
            }
        }
    },
    
    "4_functions": {
        "1_definition": {
            "basic": "def func_name(args):\n    return value",
            "default_args": "def func(x, y=10):",
            "keyword_args": "func(x=1, y=2)",
            "variable_args": "def func(*args, **kwargs):",
            "type_hints": "def func(x: int) -> str:"
        },
        "2_scope": {
            "local": "Variables inside function",
            "global": "global x  # access global variable",
            "nonlocal": "nonlocal x  # for nested functions"
        },
        "3_lambda": "lambda x, y: x + y",
        "4_decorators": {
            "basic": "@decorator\ndef func(): ...",
            "with_args": "@decorator(arg)\ndef func(): ...",
            "multiple": "@dec1\n@dec2\ndef func(): ..."
        }
    },
    
    "5_classes_oop": {
        "1_class_definition": {
            "basic": "class MyClass:\n    def __init__(self, x):\n        self.x = x",
            "inheritance": "class Child(Parent):",
            "multiple_inheritance": "class Child(Parent1, Parent2):"
        },
        "2_special_methods": {
            "init": "__init__(self, args)",
            "str": "__str__(self)  # for str() and print()",
            "repr": "__repr__(self)  # for repr()",
            "len": "__len__(self)  # for len()",
            "getitem": "__getitem__(self, key)  # for indexing"
        },
        "3_properties": {
            "getter": "@property\ndef name(self): return self._name",
            "setter": "@name.setter\ndef name(self, value): self._name = value",
            "deleter": "@name.deleter\ndef name(self): del self._name"
        },
        "4_class_methods": {
            "instance_method": "def method(self, args):",
            "class_method": "@classmethod\ndef method(cls, args):",
            "static_method": "@staticmethod\ndef method(args):"
        }
    },
    
    "6_modules_packages": {
        "1_imports": {
            "basic": "import module",
            "alias": "import module as alias",
            "specific": "from module import function, Class",
            "all": "from module import *",
            "relative": "from . import submodule\nfrom .. import parent_module"
        },
        "2_packages": {
            "structure": "package/\n  __init__.py\n  module.py",
            "init_file": "__init__.py  # makes directory a package"
        }
    },
    
    "7_error_handling": {
        "1_try_except": {
            "basic": "try:\n    # code\nexcept Exception as e:\n    # handle",
            "multiple": "try:\n    # code\nexcept TypeError:\n    # handle\nexcept ValueError:\n    # handle",
            "finally": "try:\n    # code\nfinally:\n    # cleanup",
            "else": "try:\n    # code\nexcept:\n    # handle\nelse:\n    # no exception"
        },
        "2_raising_errors": {
            "raise": "raise ValueError('message')",
            "custom": "class MyError(Exception): pass"
        }
    },
    
    "8_file_handling": {
        "1_reading": {
            "basic": "with open('file.txt', 'r') as f:\n    content = f.read()",
            "line_by_line": "with open('file.txt') as f:\n    for line in f:\n        process(line)",
            "readlines": "lines = f.readlines()"
        },
        "2_writing": {
            "write": "with open('file.txt', 'w') as f:\n    f.write('content')",
            "writelines": "f.writelines(list_of_lines)"
        },
        "3_modes": {
            "read": "'r'",
            "write": "'w'  # overwrites",
            "append": "'a'  # appends",
            "read_write": "'r+'",
            "binary": "'rb', 'wb'"
        }
    },
    
    "9_comprehensions": {
        "1_list_comp": "[x*2 for x in range(10) if x % 2 == 0]",
        "2_dict_comp": "{x: x*2 for x in range(5)}",
        "3_set_comp": "{x for x in range(10) if x % 2 == 0}",
        "4_generator_comp": "(x*2 for x in range(10))"
    },
    
    "10_advanced": {
        "1_iterators": {
            "create": "iter(collection)",
            "next": "next(iterator)",
            "custom": "class with __iter__() and __next__()"
        },
        "2_generators": {
            "function": "def gen():\n    yield value",
            "expression": "(x for x in range(10))"
        },
        "3_context_managers": {
            "with": "with open('file') as f: ...",
            "custom": "class with __enter__() and __exit__()"
        },
        "4_decorators_advanced": {
            "with_args": "def decorator(arg):\n    def actual_decorator(func): ...",
            "class_decorator": "class Decorator:\n    def __call__(self, func): ..."
        }
    }
}

def clear_screen():
    """Clear the terminal screen"""
    import os
    os.system('cls' if os.name == 'nt' else 'clear')

def display_header():
    """Display the application header"""
    print("🐍" * 50)
    print("🐍" + " " * 16 + "PYTHON LANGUAGE NAVIGATOR" + " " * 16 + "🐍")
    print("🐍" * 50)
    print()

def show_topics():
    """Display all main topics in a formatted way"""
    print("📚 MAIN TOPICS:")
    print("-" * 40)
    for topic_key in python_language.keys():
        topic_name = topic_key.split('_', 1)[1].replace('_', ' ').title()
        print(f"  {topic_key.split('_')[0]}. {topic_name}")
    print()

def show_subtopics(topic_key):
    """Display subtopics for a given topic"""
    if topic_key in python_language:
        topic_name = topic_key.split('_', 1)[1].replace('_', ' ').title()
        print(f"📖 {topic_name}:")
        print("-" * 40)
        for subtopic_key in python_language[topic_key].keys():
            subtopic_name = subtopic_key.split('_', 1)[1].replace('_', ' ').title()
            print(f"  {subtopic_key.split('_')[0]}. {subtopic_name}")
        print()
        return True
    else:
        print(f"❌ Topic '{topic_key}' not found\n")
        return False

def show_content(topic_key, subtopic_key):
    """Display content for a specific subtopic"""
    if topic_key in python_language and subtopic_key in python_language[topic_key]:
        topic_name = topic_key.split('_', 1)[1].replace('_', ' ').title()
        subtopic_name = subtopic_key.split('_', 1)[1].replace('_', ' ').title()
        
        print(f"🔍 {topic_name} → {subtopic_name}:")
        print("=" * 50)
        
        content = python_language[topic_key][subtopic_key]
        
        if isinstance(content, dict):
            for key, value in content.items():
                print(f"\n📌 {key.replace('_', ' ').title()}:")
                if isinstance(value, dict):
                    for k, v in value.items():
                        print(f"    • {k}: {v}")
                else:
                    print(f"    {value}")
        else:
            print(f"\n{content}")
        
        print("\n" + "=" * 50)
        return True
    else:
        print(f"❌ Subtopic '{subtopic_key}' not found in '{topic_key}'\n")
        return False

def search_python(keyword):
    """Search for keyword across all topics"""
    print(f"🔎 Searching for: '{keyword}'")
    print("-" * 40)
    
    found = False
    for topic_key, subtopics in python_language.items():
        topic_name = topic_key.split('_', 1)[1].replace('_', ' ').title()
        
        for subtopic_key, content in subtopics.items():
            subtopic_name = subtopic_key.split('_', 1)[1].replace('_', ' ').title()
            
            # Search in subtopic name
            if keyword.lower() in subtopic_name.lower():
                print(f"📍 {topic_name} → {subtopic_name}")
                found = True
                continue
            
            # Search in content
            search_content = content
            if isinstance(content, dict):
                search_content = str(content)
            
            if keyword.lower() in str(search_content).lower():
                print(f"📍 {topic_name} → {subtopic_name}")
                found = True
    
    if not found:
        print("❌ No results found")
    print()

def get_topic_by_choice(choice):
    """Get topic key by user choice (number or name)"""
    # Try to match by number
    for topic_key in python_language.keys():
        if topic_key.startswith(choice) or choice == topic_key.split('_')[0]:
            return topic_key
    
    # Try to match by name
    for topic_key in python_language.keys():
        topic_name = topic_key.split('_', 1)[1].replace('_', ' ').lower()
        if choice.lower() in topic_name:
            return topic_key
    
    return None

def get_subtopic_by_choice(topic_key, choice):
    """Get subtopic key by user choice (number or name)"""
    if topic_key not in python_language:
        return None
    
    # Try to match by number
    for subtopic_key in python_language[topic_key].keys():
        if subtopic_key.startswith(choice) or choice == subtopic_key.split('_')[0]:
            return subtopic_key
    
    # Try to match by name
    for subtopic_key in python_language[topic_key].keys():
        subtopic_name = subtopic_key.split('_', 1)[1].replace('_', ' ').lower()
        if choice.lower() in subtopic_name:
            return subtopic_key
    
    return None

def python_navigator():
    """Main interactive navigation function"""
    while True:
        clear_screen()
        display_header()
        
        # Show main topics
        show_topics()
        
        # Get user input
        print("Commands: 'q'=quit, 's'=search, 'b'=back")
        topic_choice = input("Enter topic number/name: ").strip()
        
        if topic_choice.lower() == 'q':
            print("👋 Goodbye! Happy coding! 🐍")
            break
        elif topic_choice.lower() == 's':
            search_term = input("Enter search term: ").strip()
            if search_term:
                clear_screen()
                display_header()
                search_python(search_term)
                input("Press Enter to continue...")
            continue
        elif topic_choice.lower() == 'b':
            continue
        
        # Find selected topic
        selected_topic = get_topic_by_choice(topic_choice)
        
        if not selected_topic:
            print("❌ Invalid topic choice")
            input("Press Enter to continue...")
            continue
        
        # Subtopic navigation loop
        while True:
            clear_screen()
            display_header()
            
            # Show subtopics for selected topic
            if not show_subtopics(selected_topic):
                break
            
            # Get subtopic choice
            print("Commands: 'b'=back to topics, 'm'=main menu")
            subtopic_choice = input("Enter subtopic number/name: ").strip()
            
            if subtopic_choice.lower() == 'b':
                break
            elif subtopic_choice.lower() == 'm':
                break
            elif subtopic_choice.lower() == 'q':
                print("👋 Goodbye! Happy coding! 🐍")
                return
            
            # Find selected subtopic
            selected_subtopic = get_subtopic_by_choice(selected_topic, subtopic_choice)
            
            if not selected_subtopic:
                print("❌ Invalid subtopic choice")
                input("Press Enter to continue...")
                continue
            
            # Show content
            clear_screen()
            display_header()
            show_content(selected_topic, selected_subtopic)
            
            # After showing content, give options
            print("\nOptions: 'b'=back to subtopics, 'm'=main menu, 'q'=quit")
            next_action = input("Choose next action: ").strip().lower()
            
            if next_action == 'm':
                break
            elif next_action == 'q':
                print("👋 Goodbye! Happy coding! 🐍")
                return
            # If 'b' or Enter, just continue to show subtopics again

def quick_demo():
    """Run a quick demo of the navigation"""
    print("🚀 Quick Demo:")
    print("-" * 30)
    show_content("1_basics", "1_variables")
    show_content("3_data_structures", "1_lists")
    show_content("4_functions", "3_lambda")

# Main execution
if __name__ == "__main__":
    try:
        python_navigator()
    except KeyboardInterrupt:
        print("\n\n👋 Program interrupted. Goodbye!")
    except Exception as e:
        print(f"\n❌ An error occurred: {e}")