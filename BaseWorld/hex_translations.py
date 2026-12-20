import pandas as pd
import numpy as np

vectors_fully_in = [ #31 hexes
                    [0,0],  #0 #center
                    [-1,0], #1 #left 1
                    [-2,0], #2 #left 2
                    [1,0],  #3 #right 1
                    [2,0],  #4 #right 2
                    [0,1],  #5 #up 1 (up is up-right because b1_center is always odd)
                    [-1,1], #6 #up 1, left 1
                    [-2,1], #7 #up 1, left 2
                    [-3,1], #8 #up 1, left 3
                    [1,1],  #9 #up 1, right 1
                    [2,1],  #10 #up 1, right 2
                    [0,2],  #11 #up 2
                    [-1,2], #12 #up 2, left 1
                    [-2,2], #13 #up 2, left 2
                    [1,2],  #14 #up 2, right 1
                    [2,2],  #15 #up 2, right 2
                    [0,3],  #16 #up 3
                    [-1,3], #17 #up 3, left 1
                    [0,-1], #18 #down 1 (down is down-right because b1_center is always odd)
                    [-1,-1],#19 #down 1, left 1
                    [-2,-1],#20 #down 1, left 2
                    [-3,-1],#21 #down 1, left 3
                    [1,-1], #22 #down 1, right 1
                    [2,-1], #23 #down 1, right 2
                    [0,-2], #24 #down 2
                    [-1,-2],#25 #down 2, left 1
                    [-2,-2],#26 #down 2, left 2
                    [1,-2], #27 #down 2, right 1
                    [2,-2], #28 #down 2, right 2
                    [0,-3], #29 #down 3
                    [-1,-3],#30 #down 3, left 1
                   ]

vectors_partial_left = [#5 hexes
                    [-3,0], #left 3
                    [-3,2], #up 2, left 3
                    [-2,3], #up 3, left 2
                    [-3,-2], #down 2, left 3
                    [-2,-3], #down 3, left 2
                   ]

vectors_partial_right = [#5 hexes
                    [3,0], #right 3
                    [3,2], #up 2, right 3
                    [1,3], #up 3, right 1 (go over just 1 instead of 2 because up odd goes right)
                    [3,-2], #down 2, right 3
                    [1,-3], #down 3, right 1 (go over just 1 instead of 2 because up odd goes right)
                   ]

vectors_partial_updown = [#2 hexes
                    [0,4], #up 4
                    [0,-4], #down 4
                   ]# total = 31+5+5+2 = 43
    
rn = [  0,  11,  77, 473]
Wn = [ 60, 364, 2188, 13132]
Hn = [ 30, 184, 1108, 6652]

def an(m,n):
    return m%Wn[n]
def bn(m,n):
    return m//Wn[n]
def xn(an,bn,n):
    return (2*an-bn%2-rn[n])/(6**n*np.sqrt(3))
def yn(an,bn,n):
    return (bn-6**n+1)/6**n

def generate_constants(W0,H0):
    M0 = W0*H0
    W1 = 6*W0+4
    H1 = 6*H0+4
    M1 = W1*H1
    m0 = np.arange(M0)
    m1 = np.arange(M1)
    a0 = m0%W0
    b0 = m0//W0
    a1_center = 6*a0-3*(b0%2)+6
    b1_center = 6*b0+5
    
    to_ret = {}
    to_ret['W0'] = W0
    to_ret['H0'] = H0
    to_ret['M0'] = M0
    to_ret['W1'] = W1
    to_ret['H1'] = H1
    to_ret['M1'] = M1
    to_ret['m0'] = m0
    to_ret['m1'] = m1
    to_ret['a0'] = a0
    to_ret['b0'] = b0
    to_ret['a1_center'] = a1_center
    to_ret['b1_center'] = b1_center
    return to_ret

def add_vectors(a1_center,b1_center,vectors,M0,W1):
    n = len(vectors)
    xvectors = np.tile(np.array(vectors)[:,0],(len(a1_center),1))
    yvectors = np.tile(np.array(vectors)[:,1],(len(a1_center),1))
    a1 = np.tile(a1_center,(n,1)).T+xvectors
    b1 = np.tile(b1_center,(n,1)).T+yvectors
    m1 = a1+(W1*b1)
    return m1

def perform_melt(rollup,all_df,which):
    if which == 'inside':
        start = 0
        stop = len(vectors_fully_in)
        df = rollup.iloc[:,start:stop]
    elif which == 'left':
        start = len(vectors_fully_in)
        stop = len(vectors_fully_in)+len(vectors_partial_left)
        df = rollup.iloc[:,start:stop]
    elif which == 'right':
        start = len(vectors_fully_in)+len(vectors_partial_left)
        stop = len(vectors_fully_in)+len(vectors_partial_left)+len(vectors_partial_right)
        df = rollup.iloc[:,start:stop]
    elif which == 'updown':
        start = len(vectors_fully_in)+len(vectors_partial_left)+len(vectors_partial_right)
        stop = len(vectors_fully_in)+len(vectors_partial_left)+\
                len(vectors_partial_right)+len(vectors_partial_updown)
        df = rollup.iloc[:,start:stop]
    c = df.columns
    df = df.reset_index()
    df = pd.melt(df, id_vars='index', value_vars=range(start,stop))
    df = df.set_index('value',verify_integrity=True)
    df.index.name = None
    df = df.sort_index()
    all_df.loc[df.index,which] = df['index']

def roll_up_resolution(constants,keep_only = None):
    M0 = constants['M0']
    W1 = constants['W1']
    a1_center = constants['a1_center']
    b1_center = constants['b1_center']
    if keep_only is not None:
        keep_only = list(set(keep_only))
        a1_center = a1_center[keep_only]
        b1_center = b1_center[keep_only]
    m1_fully_in = add_vectors(a1_center,b1_center,vectors_fully_in,M0,W1)
    m1_partial_left = add_vectors(a1_center,b1_center,vectors_partial_left,M0,W1)
    m1_partial_right = add_vectors(a1_center,b1_center,vectors_partial_right,M0,W1)
    m1_partial_updown = add_vectors(a1_center,b1_center,vectors_partial_updown,M0,W1)
    rollup_array = np.concatenate([m1_fully_in,m1_partial_left,m1_partial_right,m1_partial_updown],axis = 1)
    rollup = pd.DataFrame(rollup_array)
    if keep_only is not None:
        rollup.index = keep_only
        unique_set = set()
        for col in rollup:
            unique_set.update(rollup[col].unique())
        new_keep_only = list(unique_set)
    else:
        new_keep_only = None
    return rollup,new_keep_only

def roll_down_resolution(constants,rollup,new_keep_only = None):
    M1 = constants['M1']
    columns = ['inside','left','right','updown']
    all_df_ary = np.zeros((M1,4))+pd.NA
    all_df = pd.DataFrame(all_df_ary,columns = columns)
    for which in columns:
        perform_melt(rollup,all_df,which)
    if new_keep_only is not None:
        return all_df.loc[new_keep_only]
    else:
        return all_df

def add_coords(df,n):
    df['index'] = df.index
    df['a'] = an(df['index'],n)
    df['b'] = bn(df['index'],n)
    df['x'] = xn(df['a'],df['b'],n)
    df['y'] = yn(df['a'],df['b'],n)
    df = df.drop(columns = 'index')
    return df
    
def wrap_around(df,df_big,n):
    df['index'] = df.index
    a = df['a'].to_numpy()
    b = df['b'].to_numpy()
    bmod12 = b%12
    min_b = 2
    max_b = Hn[n]-2
    repeat = Wn[n]-4
    df['counterpart'] = pd.NA

    pattern_1_mask = (a==3) & ((bmod12 == 3)| (bmod12 == 5)| (bmod12 == 7)) & (b>min_b) & (b<max_b)
    pattern_1 = df.loc[pattern_1_mask,'index']
    df.loc[pattern_1,'counterpart'] = (df.loc[pattern_1,'index'] + repeat)
    pattern_1_counterparts = df.loc[pattern_1,'counterpart'].to_numpy()
    df.loc[pattern_1_counterparts,'counterpart'] = df.loc[pattern_1_mask]['index'].to_numpy()
    df.loc[pattern_1,'right'] = df.loc[pattern_1_counterparts,'right'].to_numpy()
    
    pattern_2_mask = (a==1) & ((bmod12 == 2)| (bmod12 == 8))& (b>min_b) & (b<max_b)
    pattern_2 = df.loc[pattern_2_mask,'index']
    df.loc[pattern_2,'counterpart'] = (df.loc[pattern_2,'index'] + repeat)
    pattern_2_counterparts = df.loc[pattern_2,'counterpart'].to_numpy()
    df.loc[pattern_2_counterparts,'counterpart'] = df.loc[pattern_2_mask]['index'].to_numpy()
    df.loc[pattern_2,'right'] = df.loc[pattern_2_counterparts,'right'].to_numpy()
    
    pattern_3_mask = (a==0) & ((bmod12 == 9)| (bmod12 == 11)| (bmod12 == 1))& (b>min_b) & (b<max_b)
    pattern_3 = df.loc[pattern_3_mask,'index']
    df.loc[pattern_3,'counterpart'] = (df.loc[pattern_3,'index'] + repeat)
    pattern_3_counterparts = df.loc[pattern_3,'counterpart'].to_numpy()
    df.loc[pattern_3_counterparts,'counterpart'] = df.loc[pattern_3_mask]['index'].to_numpy()
    df.loc[pattern_3,'right'] = df.loc[pattern_3_counterparts,'right'].to_numpy()
    df.loc[pattern_3,'updown'] = df.loc[pattern_3_counterparts,'updown'].to_numpy()
    
    
    df = df.drop(pattern_1_counterparts)
    df = df.drop(pattern_2_counterparts)
    df = df.drop(pattern_3_counterparts)
    
    swap = dict(zip(df['counterpart'], -df['index']))
    df_big = df_big.replace(swap)
    
    df = df.drop(columns = 'counterpart')
    return df,df_big

def drop_blanks(df):
    blank = pd.isna(df['inside'].to_numpy()) & \
            pd.isna(df['left'].to_numpy()) & \
            pd.isna(df['right'].to_numpy()) & \
            pd.isna(df['updown'].to_numpy())
    return df.drop(np.where(blank)[0])

def world_hexes():
    W0 = 60
    H0 = 30
    constants = generate_constants(W0,H0)
    df = pd.DataFrame(index = constants['m0'])
    df = add_coords(df,0)
    return df

def region_hexes(world_df = None):
    W0 = 60
    H0 = 30
    constants = generate_constants(W0,H0)
    if world_df is None:
        world_df = constants['m0']
    elif isinstance(world_df,pd.DataFrame):
        world_df = world_df.index
    elif isinstance(world_df,list):
        pass
    else:
        print(f"world_df was type {type(world_df)}, that's weird" )
    next_level,nko = roll_up_resolution(constants,keep_only = world_df)
    prior_level = roll_down_resolution(constants,next_level,nko)
    final_map,final_big_map = wrap_around(drop_blanks(add_coords(prior_level,1)),add_coords(next_level,0),1)
    return final_map,final_big_map

def county_hexes(region_df = None):
    W0 = 364
    H0 = 184
    constants = generate_constants(W0,H0)
    print(constants)
    if region_df is None:
        region_df = constants['m0']
    elif isinstance(region_df,pd.DataFrame):
        region_df = region_df.index
    else:
        print(f"world_df was type {type(region_df)}, that's weird" )
    next_level,nko = roll_up_resolution(constants,keep_only = region_df)
    prior_level = roll_down_resolution(constants,next_level,nko)
    return "dang, below doesn't work because of some issues with the world rollover",None
    final_map,final_big_map = wrap_around(drop_blanks(add_coords(prior_level,2)),add_coords(next_level,1),2)
    return final_map,final_big_map
