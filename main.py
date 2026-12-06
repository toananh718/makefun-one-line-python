print('\n'.join(''.join('*' if (i&j)==0 else ' ' for j in range(16)) for i in range(16)))
