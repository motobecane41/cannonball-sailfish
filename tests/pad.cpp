#include "../engine/src/main/sailfish.hpp"
#include <cassert>
int main() {
    mobile::Pad pad;
    SDL_Event e{};
    for(bool rotated:{false,true}) {
        pad.portrait=rotated;
        for(int i=0;i<4;i++) {
            auto b=mobile::controls[i];
            e.type=SDL_FINGERDOWN;
            e.tfinger.x=rotated?1-b.y:b.x; e.tfinger.y=rotated?b.x:b.y;
            e.tfinger.fingerId=(SDL_FingerID(i)<<32)+1;
            pad.event(e,mobile::controls,4);
            assert(pad.down(i));
        }
        assert(pad.down(0)&&pad.down(1));
        e.type=SDL_FINGERUP;
        pad.event(e,mobile::controls,4);
        assert(!pad.down(3)&&pad.down(2));
        e.type=SDL_WINDOWEVENT; e.window.event=SDL_WINDOWEVENT_FOCUS_LOST;
        pad.event(e,mobile::controls,4);
        for(int j=0;j<4;j++) assert(!pad.down(j));
    }
}
