# **MultiSort Algorithm: The Backbone of ECS / SoA**  
  
# SoA  
*The SoA structure is an **essential optimization** in the world of **peak performance** applications.*  
For things like  
- Real ime games and game engines  
- Scientific computing / simulation  
- Data-oriented architecture  
- Databases  
- Machine Learning  
- Image / Signal processing  
- Networking / Packet processing  
- Finance / quantitative systems  
*Basically everywhere where performance matters.*  
SoA is an very important architectural pattern, that will massively increase performance.  
  
## How SoA works  
Imagine you are building an application, that requires to store the data of the users in runtime.  
There are a lot components to a user's data, for example, the username (string), password (string), ID (integer), Settings (struct) ...  
Usually you would put them all in one struct:  
```cpp  
struct UserData {  
	std::string username;  
	std::string password;  
	int id;  
	struct Settings {  
		...  
	} settings;  
	...  
};  
```  
And this is a every common pattern: the OOP (Object Oriented Programming) pattern.  
But, in the world of high performance appilications, it's not the optimal solution.  
  
When you store everything in one struct, they are forced to be grouped together in memory. In that case, when you need to read the one type of data of a user, you have to load everything of that struct into cache, then read the part you want.  
And loading things into memory is not that fast, and it will fill up the cache very fast if you have a very big struct.  
Another disadventage is when you need to for-each an attribute of all users, your cache locality will be very bad, because each valid data (the data you are intended to read) is separated by the other data in the struct.  
And SoA exists, so solve this problem.  
  
When you put every thing into one struct, and have an array of it (`std::vector<UserData>`), it's called an AoS (Array of Struct).  
And SoA (Struct of Array) is the exact opposite: you put each attribute in an array, and each user will have an index assigned to them, where the element of that index in each array is teh data belongs to this user.  
```cpp  
struct UserDataBuffer {  
	std::vector<std::string> username;  
	std::vector<std::string> password;  
	std::vector<int> id;  
	std::vector<struct Settings {...}> settings;  
};  
```  
**Terminology**  
*A SoA struct* refers to something like `UserDataBuffer` above, who is a struct that stores all the arrays.  
*A SoA object* refers to an object of a SoA struct.  
*"An entry"* refers to all the data an index is according to, in a SoA object.  
  
# Background Knowledge  
  
## `std::sort`  
Internally is merge sort, which is the fastest sorting algorithm for comparison based sorting possible.  
You can use customized comparator for `std::sort`, by passing a lambda predicate to it as the third parameter.  
The lambda needs 2 parameters, `a` and `b`, which is the 2 values that are comparing.  
And the return value is `bool`, which means **is it true that `a` is smaller then `b`?**(in ascending order) or **is it true that `a` should be before `b` in the array?**  
**Example usage:**  
```cpp  
#include <algorithm>  
using T = decltype(vec)::value_type;  
std::sort(vec.begin(), vec.end(), [](const T& a, const T& b) -> bool {  
	return a < b;  
})  
```  
  
## `std::move`  
Widely used for moving non-POD types such as `std::string` and `std::vector`, who allocates heap memory.  
  
When a `std::string` is created, it allocates memory in the heap. If now you assign it to another `std::string` object, it will **allocate a new piece of memory** in the heap, and **copy the entire thing**.  
And those 2 operations are not fast, and if we don't need a brand new copy, why would we copy the value?  
That's where move operation comes in.  
In a move operation of a `std::string`, the memory of the old object will not be freed, no new memory will be allocated, and no copy will be done. The only thing that happened is that the new string starts to use the data of the old string, and the old string is marked invalid.  
*For those advanced people who is curious about how it actually moved:*  
*First, the move semantics are called, which set the data pointer of the new string as the data pointer of the old string, and then set the data pointer of the old pointer to `nullptr`.*  
  
And `std::move` is just triggering the move operation.  
*For those advanced people who is curious about the nature of C++, all `std::move` does is cast the parameter into right value, so that the move semantics will trigger.*  
  
**Example usage:**  
```cpp  
#include <utility>  
std::vector oldVec = { 39, 42, 67, 95 };  
std::vector newVec = std::move(oldVec);  
```  
  
## Dirty and Clean data  
*This is technically not a concept in normal programming field, but in the CPU architecture. But it represents the same thing.*  
  
**Definition (In CPU Architecture): When there are multiple reference of a data, and one of the reference is modified, then that data will become dirty.**  
**Definition (In our case / normal programming sense): The data that cannot be overriten is dirty data.**  
  
And clean data is just the opposite of dirty data: **the data we can overwrite.**  
  
# The Problem  
When there is an SoA object (a bunch of arrays, that have the same size, and the elements of an index in all arrays belong to the same entity), and it's unorderered, and we need to sort it with one of it's attributes.  
*Attension, the purpose of this problem is not to force you to implement `std::sort`, but to use it - the sorting part should be done with `std::sort`.*  
  
# Logic  
## The Index Array  
Since `std::sort` can only sort one array, and will only manipulate one array, we cannot directly sort the order array (the array of the attribute that we are targeting to sort with).  
Instead, we need to allocate a new array: the index array (type: int), that stores the indices of the sorted order array.  
The definition of the index array is that **the value of each element of the index array as a index, is according to the indices of the SoA object.** In another word, when I look at an element of the index array, **the value of it will be the index of the SoA entry that it is according to**. In human word, the index array will be representing how the sorted SoA object looks like, but storing each entry not as actual value, but as the index of the actual value in the SoA object.  
  
We will first initialize the index array so that it satisfy the definition. It would be value from `0` to `N - 1`:  
```cpp  
std::vector<int> indexArray(N);  
for (int i = 0; i < indexArray.size(); i++) {  
	indexArray[i] = i;  
}  
```  
  
## Sort the index array  
We would be required to use the customized predicate for the `std::sort` to sort the index array.  
Since the index array will represent the entries of the SoA object, we will sort the index array according to the order array.  
As we are sorting the index array, for the range of sorting (the first 2 parameters of `std::sort`), we would just use the begin and end for the index array.  
And for the predicate:  
```  
since we sort the index array according to the order array  
	and  
	since the elements of the index array is the index of the entries in the SoA struct  
	and  
	since the order array is one of the arrays in the SoA struct  
	therefore the elements of the index array is the index of the entries in the order array  
therefore we use an element of the index array as the index, and use that index on the order array to find the value that we are actually comparing.  
```  
So the implementation will be:  
```cpp  
std::sort(indexArray.begin(), indexArray.end(), [&](int aIndex, int bIndex) {  
	return pred(orderArray[aIndex], orderArray[bIndex]);  
});  
```  
  
## Apply the index array to the SoA object  
The most optimal way to apply the index array without any new allocation is with an circular switching logic.  
*For understanding purposes, I would make a new array. But it can be eliminated without changing logic.*  
  
### Review of the index array  
After sorting, when we look at the index array, it appears as how the sorted SoA array will look like, using the indices to describe them.  
The concept can be abstract into **for an element of the index array, it stores what entry in the SoA object should be there.**  
In another word, it stores **where the correct entry is, for this location.** Or in another word, it stores when creating the new sorted SoA object, **where does the new entry of that location come from.**  
  
### THE CORE LOGIC  
And now lets talk about dirty and clean data, and actual core logic.  
When the index array is first sorted, it's not updated on the actual SoA object. so the entire SoA object is *dirty*.  
Now, pretend I ignore the law of dirty data, and *force assign* the an entry in the SoA object with the *correct data* of it (the entry that **the element in the index buffer that have the same index as it** (the index array element of that entry) is pointing to).  
And now, the *correct data entry* becomes a clean data entry. Because it's value is already moved to it's correct location. So now it can be overwritten, since the old "incorrect" value that stays inplace is garbage right now.  
So now we can safely assign the *correct data entry* with it's own *correct data entry*. And for that *correct data entry* we can do the same thing. And this loop goes on forever, until the *correct data entry* of the last entry points to the first ever entry that we *force assigned*.  
And that's where we resolve the *force assign* problem:  
Since the last entry want the data of the first entry, we can just move the data of the first entry in a temporary location, and then give it to the last entry after everything ends.  
  
### Completing everything else  
The logic explained above solves one linked structure (or one circle), but there are potentially more then one of them.  
So we can keep a bool array: `visited` that stores weither an entry is cleared or not.  
And then do a for loop through every entry, if it is not visited, run the above logic with it as the first entry, and mark every entry the circle touches visited. if it is visited then just skip it.  
  
# Implementation  
https://github.com/TXWD1234/TXLib/blob/main/TXUtility/include/tx/algorithm.hpp  
*So yesterday I was writing the doc and reviewing my code, and I actually found a faster way of doing this, completely eliminating the `visited` array....*  
*We can use `i32` for index array, and then use bit packing to pack the `visited` boolean value in the index.*  
  
```cpp  
// Copyright (c) 2025 TXLib. Licensed under the MIT License.  
// Module: TXUtility  
  
#pragma once  
#include "impl/basic_utils.hpp"  
#include <type_traits>  
#include <iterator>  
#include <concepts>  
  
namespace tx {  
  
template <class Pred, std::contiguous_iterator it_t, std::contiguous_iterator... multi_it_t>  
    requires std::invocable<Pred, std::iter_value_t<it_t>, std::iter_value_t<it_t>>  
void sort_multi(it_t begin, it_t end, Pred&& pred, multi_it_t const&... byProducts) {  
	std::vector<u32> indexArray(static_cast<u32>(end - begin));  
	for (u32 i = 0; i < indexArray.size(); i++) {  
		indexArray[i] = i;  
	}  
  
	auto* begin_ptr = std::to_address(begin);  
  
	std::sort(indexArray.begin(), indexArray.end(), [&](u32 a, u32 b) {  
		return pred(begin_ptr[a], begin_ptr[b]);  
	});  
  
	std::vector<u8> visited(indexArray.size(), 0);  
  
	[&](auto*... byProducts_ptrs) {  
		for (u32 i = 0; i < visited.size(); i++) {  
			if (visited[i] || i == indexArray[i]) continue;  
  
			u32 indexBegin = i;  
  
			auto tempPrimary = std::move(begin_ptr[indexBegin]);  
			auto tempByProduct = std::make_tuple(std::move(byProducts_ptrs[indexBegin])...);  
			u32 cur = indexBegin;  
			u32 next = indexArray[indexBegin];  
			while (next != indexBegin) {  
				begin_ptr[cur] = std::move(begin_ptr[next]);  
				((byProducts_ptrs[cur] = std::move(byProducts_ptrs[next])), ...);  
  
				visited[cur] = 1;  
				cur = next;  
				next = indexArray[next];  
			}  
			visited[cur] = 1;  
			begin_ptr[cur] = std::move(tempPrimary);  
			std::apply(  
			    [&](auto&&... jtempByProducts) {  
				    ((byProducts_ptrs[cur] = std::move(jtempByProducts)), ...);  
			    },  
			    tempByProduct);  
		}  
	}(std::to_address(byProducts)...);  
}  
} // namespace tx  
```