def discretize(arr):
    sorted_arr=sorted(set(arr))
    mapping={v:i+1 for i,v in enumerate(sorted_arr)}
    reverse_mapping={i+1:v for i,v in enumerate(sorted_arr)}
    new_arr=[mapping[x] for x in arr]
    return new_arr,mapping,reverse_mapping
