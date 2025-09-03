def forca(erro):
    if erro == 0:
        return """__________
|/       |
|       
|      
|        
|__          """
    elif erro == 1:
        return """__________
|/       |
|       ( )
|      
|       
|__          """
    elif erro == 2:
        return """__________
|/       |
|       ( )
|        |
|       
|__          """
    elif erro == 3:
        return """__________
|/       |
|       ( )
|      --|
|         
|__          """
    elif erro == 4:
        return """__________
|/       |
|       ( )
|      --|--
|         
|__          """
    elif erro == 5:
        return """__________
|/       |
|       ( )
|      --|--
|       /   
|__          """
    elif erro == 6:
        return """__________
|/       |
|       ( )
|      --|--
|       / \  
|__          """


def titulo(msg, tam=42):
    print('\033[7m-'*tam+'\033[m')
    print('\033[7m'+ msg.center(tam)+'\033[m')
    print('\033[7m-'*tam+'\033[m')

