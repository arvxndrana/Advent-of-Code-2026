#include <iostream>
#include <iomanip>

int main(void)
{
	std::string path = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv";
	std::string instructions = "vvvvvv";
	
	int distance_travelled = 0;
	
	int current_position = 0;
	int previous_position = 0;
	
	int instructions_length = instructions.size();
	
	int i = 0;
	while (i < instructions_length)
	{
		if (path[current_position] == instructions[i]) // this line geniunely took me 3 hours to come up wtf
		{
		 	current_position++;
		}
		
		while (path[current_position] != instructions[i])
		{
			current_position++;
		}
		
		distance_travelled += (current_position - previous_position);
		
		previous_position = current_position;
		
		
		std::cout << path << std::endl;
		std::cout << std::setw (current_position+1) << '^' << std::endl;
	}
	
	std::cout << distance_travelled;
	
	return 0;
}
