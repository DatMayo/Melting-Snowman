# Snowman ASCII Art stages with smoother transitions
STAGES = [
    # Stage 0: Full snowman (0 mistakes)
    """
     ___  
    /___\\ 
    (o o) 
    ( : ) 
    ( : ) 
    """,
    # Stage 1: Snowman loses bottom (1 mistake)
    """
     ___  
    /___\\ 
    (o o) 
    ( : ) 
     ' ' 
    """,
    # Stage 2: Snowman loses body (2 mistakes)
    """
     ___  
    /___\\ 
    (o o) 
     \ /  
      '   
    """,
    # Stage 3: Snowman's head starts melting (3 mistakes)
    """
     ___  
    /___\\ 
    (o o) 
     \_/  
          
    """,
    # Stage 4: Only the head remains (4 mistakes)
    """
     ___  
    /___\\ 
    (o o) 
          
          
    """,
    # Stage 5: Head starts melting (5 mistakes)
    """
     ___  
    /   \ 
     o o  
          
          
    """,
    # Stage 6: Snowman completely melted (6 mistakes)
    """
     _ _  
    /   \ 
    o   o  
          
          
    """
]
