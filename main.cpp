// Imports
#include <iostream>
#include "lib/console_utils.h"

int  main() 
{
    while (true)
    {
        std::cout << "RPG Core" << std::endl;
        std::cout << "1. Jugar" << std::endl;
        std::cout << "2. Salir" << std::endl;

        int op_var_1 = 0;
        std::cout << "> ";
        std::cin >> op_var_1;

        if (op_var_1 == 1)
        {
            std::cout << "funciona" << std::endl;
        }       
        else if (op_var_1 == 2)
        {
            break;
        }
        else
        {
            std::cout << "opcion incorrecta\n" << std::endl;
            clearConsole();
        }
    }

    return 0;
}