Name: cannonball
Version: 0.1
Release: 7
License: LicenseRef-Cannonball
Summary: CannonBall SDL2 engine for Sailfish OS
BuildRequires: pkgconfig(sdl2)
BuildRequires: desktop-file-utils
%description
CannonBall engine with touch controls. No arcade ROMs included.
%prep
%build
make -j4 CXXFLAGS="-O2 $(pkg-config --cflags sdl2)" LIBS="$(pkg-config --libs sdl2)"
%install
install -Dm755 cannonball %{buildroot}/usr/bin/cannonball
install -Dm644 cannonball.desktop %{buildroot}/usr/share/applications/cannonball.desktop
mkdir -p %{buildroot}/usr/share/cannonball
cp -r engine/res engine/roms/roms.txt pad.bmp aide.bmp %{buildroot}/usr/share/cannonball/
for n in 86 108 128 172; do
 install -Dm644 icons/${n}x${n}/cannonball.png %{buildroot}/usr/share/icons/hicolor/${n}x${n}/apps/cannonball.png
done
%files
%license engine/docs/license.txt vendor/BOOST-COPYRIGHT
/usr/bin/cannonball
/usr/share/cannonball
/usr/share/applications/cannonball.desktop
/usr/share/icons/hicolor/*/apps/cannonball.png
