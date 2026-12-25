SRC = $(filter-out %/rendergl.cpp %/rendergles.cpp,$(shell find engine/src/main -name '*.cpp'))
OBJS = $(SRC:.cpp=.o)
cannonball: $(OBJS)
	$(CXX) $(LDFLAGS) -o $@ $^ $(LIBS) -lm -pthread
%.o: %.cpp
	$(CXX) $(CXXFLAGS) -std=gnu++14 -Ivendor -Iengine/src/main -c $< -o $@
clean:
	rm -f $(OBJS) cannonball

engine/src/main/main.o engine/src/main/sdl2/rendersurface.o: engine/src/main/mobile.hpp engine/src/main/arcade.h
