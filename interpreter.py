var={}

def execute_thing(line):
     if not line or line.startswith('🤫'):
        return
     token = line.split()
     command = token[0]

     if command == '📃':
          try:
               c_to_print = line.split('🔤')[1]
               print(c_to_print)
          except:
               print("Syntax error has occured!")
     elif command == '📦': #📦 name 🍔 value
          var_name = token[1]
          raw_value = token[3] 
          final_value = None

          if raw_value.startswith('🔢'):
            clean_number_str = raw_value.strip('🔢')
            try:
                final_value = int(clean_number_str)
            except ValueError:
                print(f"Syntax Error: The value '{clean_number_str}' inside 🔢...🔢 is not a valid number.")
                return
          elif raw_value.startswith('🔤'):
               clean_thing = raw_value.strip('🔤')
               final_value = str(clean_thing)
          if final_value is not None:
               var[var_name] = final_value
               print(f"stored {var_name} and value is {final_value}")
          else:
               print("An fucking error has ocurred")
     elif command =='📃📦':
          var_name = token[1]
          if var_name in var:
               print(var[var_name])


emlang_file = 'program.emlang'

with open(emlang_file, 'r', encoding='utf-8') as f:
     for line in f:
          execute_thing(line.strip())