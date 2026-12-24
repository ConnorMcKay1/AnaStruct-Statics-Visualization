print("Beam Deflection file")

import anastruct as anas




# [SIMPLE_BEAM]
# just creates a simple beam with 2 fixed endpoints, and a force distributed
# along the entire length of the beam. Displays 2 windows: structure & displacement
def simple_beam():
    print("ENTERING: simple_beam")

    ss = anas.SystemElements()

    # 2 elements for each end of the beam
    ss.add_element(location=[[2,0],[7,0]])

    # 2 fixed supports for each end of the beam
    ss.add_support_fixed(node_id=1)
    ss.add_support_fixed(node_id=2)

    # applying a distributed load to the entire beam's length
    ss.q_load(q=-10, element_id=ss.id_last_element, direction='element')


    ss.solve()
    ss.show_structure()
    ss.show_displacement(factor=20)

#simple_beam()




# create designs for the center bar:
#   end (rectangle (double walled / filets))
#   on center (2 fixed endpoints)
#   top down / latteral forces? (otherwise can't currently think of way to analize the ubolt slots)


def cross_section_view():
    print("ENTERING: cross_section_view")
    
    ss = anas.SystemElements()
    
    # thule evo bar
    #ss.add_element(location=[[-5,0],[5,0]])
    
    # outside diameter
    ss.add_element(location=[[0,0],[1.25,0]])
    ss.add_element(location=[[1.75,0],[3,0]])
    ss.add_element(location=[[3,0],[3,1.5]])
    ss.add_element(location=[[3,1.5],[0,1.5]])
    ss.add_element(location=[[0,1.5],[0,0]])
    
    # fixed supports where center_bar meets thule evo bar
    ss.add_support_fixed(node_id=2)
    ss.add_support_fixed(node_id=3)
    
    # spring supports at the corners to mimic rotational moment allowed
    ss.add_support_spring(node_id=1, translation=2, k=400)
    ss.add_support_spring(node_id=4, translation=2, k=400)
    
    # load is being distributed along the top of center_bar
    ss.q_load(q=-10, element_id=4, direction='element')
    
    # load being applied lateraly to top-left-edge of center_bar
    ss.point_load(node_id=6, Fx=100, rotation=45)

    

    ss.solve()
    ss.show_structure()
    ss.show_displacement(factor=20)

 
cross_section_view()




def test():
    ss = anas.SystemElements()
    
    ss.add_element(location=[5, 5])
    ss.add_support_spring(node_id=1, translation=3, k=1000)
    ss.add_support_spring(node_id=-1, translation=2, k=1000)

    ss.q_load(q=10, element_id=ss.id_last_element, direction='x')

    

    ss.solve()
    ss.show_structure()
    ss.show_displacement(factor=20)
    
#test()