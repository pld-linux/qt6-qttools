# Note on packaging .cmake files for plugins:
# Base Qt6${component}Config.cmake file includes all existing Qt6${component}_*Plugin.cmake
# files, which trigger check for presence of plugin module in filesystem.
# Thus, for plugins separated into subpackages, we package plugins .cmake file
# together with module, and the rest of .cmake files in appropriate -devel subpackage.
#
# TODO:
# - lipi bcond/BRs?
# - -doc/-doc-qch mess: make packages per library (then split qt6-doc and qt6-doc-qch) or per submodule (like in qt5)?
# - move files out of Qt6Qml/Qt6Qml-devel to packages they belong to
# - build qtopenapi component (BR: maven)
#
# Conditional build:
# -- build targets
%bcond_without	doc				# Documentation
# -- build system
%bcond_with	samurai				# use ninja instead of samurai

# cmake autogen (moc/uic/rcc) spawns many threads per job; on high-core
# machines this exhausts RLIMIT_NPROC and aborts the build. Cap to 16.
%define		_smp_ncpus_max	16

Summary:	Development tools for Qt 6
Summary(pl.UTF-8):	Narzędzia programistyczne dla Qt 6
Name:		qt6-qttools
Version:	6.12.1
Release:	0.1
License:	LGPL v3 or GPL v2 or GPL v3 or commercial
Group:		X11/Libraries
Source0:	https://download.qt.io/official_releases/qt/6.12/%{version}/submodules/qttools-everywhere-src-%{version}.tar.xz
# Source0-md5:	30152f22cee58785095ce402852893f4
URL:		https://www.qt.io/
BuildRequires:	EGL-devel
BuildRequires:	GConf2-devel
BuildRequires:	OpenGL-devel
BuildRequires:	Vulkan-Loader-devel
BuildRequires:	alsa-lib-devel
BuildRequires:	at-spi2-core-devel
BuildRequires:	bluez-libs-devel
# qdoc
BuildRequires:	clang-devel
BuildRequires:	cmake >= 3.22
BuildRequires:	dbus-devel >= 1.2
BuildRequires:	double-conversion-devel
BuildRequires:	ffmpeg-devel
BuildRequires:	flite-devel
BuildRequires:	fontconfig-devel
BuildRequires:	freetype-devel >= 2.2.0
BuildRequires:	gdb
BuildRequires:	glib2-devel >= 1:2.32.0
BuildRequires:	grpc-devel
BuildRequires:	gstreamer-devel >= 1.0
BuildRequires:	gstreamer-gl-devel >= 1.0
BuildRequires:	gstreamer-plugins-bad-devel >= 1.0
BuildRequires:	gstreamer-plugins-base-devel >= 1.0
BuildRequires:	gypsy-devel
BuildRequires:	harfbuzz-devel >= 4.3.0
BuildRequires:	harfbuzz-subset-devel >= 4.3.0
BuildRequires:	hunspell-devel
BuildRequires:	jasper-devel
BuildRequires:	lcms2-devel
BuildRequires:	libb2-devel
BuildRequires:	libjpeg-devel
BuildRequires:	libmng-devel
BuildRequires:	libpng-devel >= 2:1.6.0
BuildRequires:	libstdc++-devel >= 6:10
BuildRequires:	liburing-devel
BuildRequires:	libva-devel
BuildRequires:	libwebp-devel
BuildRequires:	libxcb-devel >= 1.12
BuildRequires:	libxml2-devel
BuildRequires:	minizip-devel
BuildRequires:	mtdev-devel
%{!?with_samurai:BuildRequires:	ninja >= 1.7.2}
BuildRequires:	openssl-devel >= 1.1.1
BuildRequires:	opus-devel >= 1.3.1
BuildRequires:	pciutils-devel
BuildRequires:	pcre2-16-devel >= 10.20
BuildRequires:	pcsc-lite-devel
BuildRequires:	pipewire-devel >= 0.3
BuildRequires:	pkgconfig
BuildRequires:	poppler-cpp-devel
BuildRequires:	protobuf-c-devel
BuildRequires:	protobuf-devel
BuildRequires:	pulseaudio-devel
BuildRequires:	python3 >= 1:3.8
BuildRequires:	python3-devel-tools
BuildRequires:	python3-html5lib
BuildRequires:	python3-modules >= 1:3.8
BuildRequires:	re2-devel >=  20230601
BuildRequires:	rpm-build >= 4.6
BuildRequires:	rpmbuild(macros) >= 2.047
%{?with_samurai:BuildRequires:	samurai}
BuildRequires:	sed >= 4.0
BuildRequires:	snappy-devel
BuildRequires:	speech-dispatcher-devel
BuildRequires:	tar >= 1:1.22
BuildRequires:	udev-devel
BuildRequires:	wayland-devel >= 1.15
BuildRequires:	xcb-util-cursor-devel >= 0.1.1
BuildRequires:	xcb-util-devel >= 0.1.1
BuildRequires:	xcb-util-image-devel >= 0.3.9
BuildRequires:	xcb-util-keysyms-devel >= 0.3.9
BuildRequires:	xcb-util-renderutil-devel >= 0.3.9
BuildRequires:	xcb-util-wm-devel >= 0.3.9
BuildRequires:	xorg-lib-libICE-devel
BuildRequires:	xorg-lib-libSM-devel
BuildRequires:	xorg-lib-libX11-devel
BuildRequires:	xorg-lib-libXcursor-devel
BuildRequires:	xorg-lib-libXext-devel
BuildRequires:	xorg-lib-libXfixes-devel
BuildRequires:	xorg-lib-libXi-devel
BuildRequires:	xorg-lib-libXinerama-devel
BuildRequires:	xorg-lib-libXrandr-devel
BuildRequires:	xorg-lib-libXrender-devel >= 0.6
BuildRequires:	xorg-lib-libxkbcommon-devel >= 0.9.0
BuildRequires:	xorg-lib-libxkbcommon-x11-devel >= 0.9.0
BuildRequires:	xz
BuildRequires:	zlib-devel >= 1.0.8
BuildRequires:	zstd-devel >= 1.3
BuildRequires:	Qt6Core-devel
BuildRequires:	Qt6Concurrent-devel
BuildRequires:	Qt6DBus-devel
BuildRequires:	Qt6InputSupport-devel
BuildRequires:	Qt6PrintSupport-devel
BuildRequires:	Qt6Qml-devel
BuildRequires:	Qt6Widgets-devel
BuildRequires:	qt6-build
Requires:	Qt6Core = %{version}
Requires:	Qt6Gui = %{version}
Requires:	Qt6Widgets = %{version}
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%define		filterout	-flto

%define		qt6dir		%{_libdir}/qt6

%description
Qt is a cross-platform application and UI framework. Using Qt, you can
write web-enabled applications once and deploy them across desktop,
mobile and embedded systems without rewriting the source code.

This package contains additional tools for building Qt applications.

%description -l pl.UTF-8
Qt to wieloplatformowy szkielet aplikacji i interfejsów użytkownika.
Przy użyciu Qt można pisać aplikacje powiązane z WWW i wdrażać je w
systemach biurkowych, przenośnych i wbudowanych bez przepisywania kodu
źródłowego.

Ten pakiet zawiera dodatkowe narzędzia do budowania aplikacji Qt.

%package -n qt6-doctools
Summary:	Qt6 doc tools package
Group:		X11/Development/Tools
Requires:	Qt6Core = %{version}
Requires:	Qt6Gui = %{version}
Requires:	Qt6Help = %{version}
Requires:	Qt6Qml = %{version}
Requires:	Qt6Sql = %{version}
Requires:	Qt6Sql-sqldriver-sqlite3 = %{version}
Requires:	qt6-doc-common

%description -n qt6-doctools
Qt6 doc tools package.

%package -n qt6-assistant
Summary:	Qt documentation browser
Summary(pl.UTF-8):	Przeglądarka dokumentacji Qt
Group:		X11/Development/Tools
Requires:	Qt6Core = %{version}
Requires:	Qt6Gui = %{version}
Requires:	Qt6Help = %{version}
Requires:	Qt6Network = %{version}
Requires:	Qt6PrintSupport = %{version}
Requires:	Qt6Sql = %{version}
Requires:	Qt6Sql-sqldriver-sqlite3 = %{version}
Requires:	Qt6Widgets = %{version}

%description -n qt6-assistant
Qt Assistant is a tool for browsing on-line documentation with
indexing, bookmarks and full-text search.

%description -n qt6-assistant -l pl.UTF-8
Qt Assistant to narzędzie do przeglądania dokumentacji z możliwością
indeksowania, dodawania zakładek i pełnotekstowego wyszukiwania.

%package -n qt6-designer
Summary:	IDE used for GUI designing with Qt 6 library
Summary(pl.UTF-8):	IDE służące do projektowania GUI przy użyciu biblioteki Qt 6
Group:		X11/Applications
Requires:	Qt6Core = %{version}
Requires:	Qt6Designer = %{version}
Requires:	Qt6Gui = %{version}
Requires:	Qt6Network = %{version}
Requires:	Qt6PrintSupport = %{version}
Requires:	Qt6Widgets = %{version}
Requires:	Qt6Xml = %{version}

%description -n qt6-designer
An advanced tool used for GUI designing with Qt 6 library.

%description -n qt6-designer -l pl.UTF-8
Zaawansowane narzędzie służące do projektowania interfejsu graficznego
przy użyciu biblioteki Qt 6.

%package -n qt6-linguist
Summary:	Translation helper for Qt 6
Summary(pl.UTF-8):	Aplikacja ułatwiająca tłumaczenie aplikacji opartych na Qt 6
Group:		X11/Development/Tools
Requires:	Qt6Core = %{version}
Requires:	Qt6Gui = %{version}
Requires:	Qt6PrintSupport = %{version}
Requires:	Qt6Qml = %{version}
Requires:	Qt6UiTools = %{version}
Requires:	Qt6Widgets = %{version}

%description -n qt6-linguist
Translation helper for Qt 6.

%description -n qt6-linguist -l pl.UTF-8
Aplikacja ułatwiająca tłumaczenie aplikacji opartych na Qt 6.

%package -n qt6-qdbus
Summary:	Qt6 DBus tools
Summary(pl.UTF-8):	Narzędzia Qt6 do magistrali DBus
Group:		X11/Applications
Requires:	Qt6Core = %{version}
Requires:	Qt6DBus = %{version}
Requires:	Qt6Gui = %{version}
Requires:	Qt6Widgets = %{version}
Requires:	Qt6Xml = %{version}

%description -n qt6-qdbus
This package contains the qdbus and qdbusviewer tools.

%description -n qt6-qdbus -l pl.UTF-8
Ten pakiet zawiera narzędzia qdbus i qdbusviewer.

%package doc
Summary:	Qt6 Tools documentation in HTML format
Summary(pl.UTF-8):	Dokumentacja do narzędzi Qt6 w formacie HTML
Group:		X11/Development/Libraries
Requires:	qt6-doc-common = %{version}
BuildArch:	noarch

%description doc
Qt6 Tools documentation in HTML format.

%description doc -l pl.UTF-8
Dokumentacja do narzędzi Qt6 w formacie HTML.

%package doc-qch
Summary:	Qt6 Tools documentation in QCH format
Summary(pl.UTF-8):	Dokumentacja do narzędzi Qt6 w formacie QCH
Group:		X11/Development/Libraries
Requires:	qt6-doc-common = %{version}
BuildArch:	noarch

%description doc-qch
Qt6 Tools documentation in QCH format.

%description doc-qch -l pl.UTF-8
Dokumentacja do narzędzi Qt6 w formacie QCH.

%package examples
Summary:	Qt6 Tools examples
Summary(pl.UTF-8):	Przykłady do narzędzi Qt6
Group:		X11/Development/Libraries
BuildArch:	noarch

%description examples
Qt6 Tools examples.

%description examples -l pl.UTF-8
Przykłady do narzędzi Qt6.

%package -n Qt6Designer
Summary:	Qt6 Designer libraries
Summary(pl.UTF-8):	Biblioteki Qt6 Designer
Group:		X11/Libraries
Requires:	Qt6Core = %{version}
Requires:	Qt6Gui = %{version}
Requires:	Qt6Widgets = %{version}
Requires:	Qt6Xml = %{version}

%description -n Qt6Designer
The Qt6 Designer libraries provide classes to create your own custom
widget plugins for Qt Designer and classes to access Qt Designer
components.

%description -n Qt6Designer -l pl.UTF-8
Biblioteki Qt6 Designer dostarczają klasy do tworzenia wtyczek Qt
Designera do obsługi własnych widgetów oraz klasy pozwalające na
dostęp do komponentów Qt Designera.

%package -n Qt6Designer-devel
Summary:	Qt6 Designer libraries - development files
Summary(pl.UTF-8):	Biblioteki Qt6 Designer - pliki programistyczne
Group:		X11/Development/Libraries
Requires:	OpenGL-devel
Requires:	Qt6Core = %{version}
Requires:	Qt6Designer = %{version}
Requires:	Qt6Gui = %{version}
Requires:	Qt6Widgets = %{version}
Requires:	Qt6Xml = %{version}

%description -n Qt6Designer-devel
Header files for Qt6 Designer libraries.

%description -n Qt6Designer-devel -l pl.UTF-8
Pliki nagłówkowe bibliotek Qt6 Designer.

%package -n Qt6Designer-plugin-qquickwidget
Summary:	QQuickWidget (Quick2) plugin for Qt6 Designer
Summary(pl.UTF-8):	Wtyczka QQuickWidget (Quick2) dla Qt6 Designera
Group:		X11/Libraries
Requires:	Qt6Designer = %{version}
Requires:	Qt6Quick = %{version}

%description -n Qt6Designer-plugin-qquickwidget
QQuickWidget (Quick2) plugin for Qt6 Designer.

%description -n Qt6Designer-plugin-qquickwidget -l pl.UTF-8
Wtyczka QQuickWidget (Quick2) dla Qt6 Designera.

%package -n Qt6Help
Summary:	Qt6 Help library
Summary(pl.UTF-8):	Biblioteka Qt6 Help
Group:		X11/Libraries
Requires:	Qt6Core = %{version}
Requires:	Qt6Gui = %{version}
Requires:	Qt6Sql = %{version}
Requires:	Qt6Widgets = %{version}

%description -n Qt6Help
Qt6 Help library provides classes for integrating online documentation
in applications.

%description -n Qt6Help -l pl.UTF-8
Biblioteka Qt6 Help dostarcza klasy służące do integracji dokumentacji
online w aplikacjach.

%package -n Qt6Help-devel
Summary:	Qt6 Help library - development files
Summary(pl.UTF-8):	Biblioteka Qt6 Help - pliki programistyczne
Group:		X11/Development/Libraries
Requires:	Qt6Core-devel = %{version}
Requires:	Qt6Gui-devel = %{version}
Requires:	Qt6Help = %{version}
Requires:	Qt6Sql-devel = %{version}
Requires:	Qt6Widgets-devel = %{version}

%description -n Qt6Help-devel
Header files for Qt6 Help library.

%description -n Qt6Help-devel -l pl.UTF-8
Pliki nagłówkowe biblioteki Qt6 Help.

%package -n Qt6UiTools
Summary:	Qt6 Ui Tools library
Summary(pl.UTF-8):	Biblioteka Qt6 Ui Tools
Group:		X11/Development/Libraries
Requires:	OpenGL
Requires:	Qt6Core = %{version}
Requires:	Qt6Gui = %{version}
Requires:	Qt6Widgets = %{version}

%description -n Qt6UiTools
Qt6 Ui Tools library provides classes to handle forms created with Qt
Designer.

%description -n Qt6UiTools -l pl.UTF-8
Biblioteka Qt6 Ui Tools dostarcza klasy do obsługi formularzy
utworzonych przy użyciu Qt Designera.

%package -n Qt6UiTools-devel
Summary:	Qt6 Ui Tools library - development files
Summary(pl.UTF-8):	Biblioteka Qt6 Ui Tools - pliki programistyczne
Group:		X11/Development/Libraries
Requires:	OpenGL-devel
Requires:	Qt6Core-devel = %{version}
Requires:	Qt6Gui-devel = %{version}
Requires:	Qt6UiTools = %{version}
Requires:	Qt6Widgets-devel = %{version}

%description -n Qt6UiTools-devel
Header files and static Qt6 Ui Tools library.

Qt6 Ui Tools library provides classes to handle forms created with Qt
Designer.

%description -n Qt6UiTools-devel -l pl.UTF-8
Pliki nagłówkowe i statyczna biblioteka Qt6 Ui Tools.

Biblioteka Qt6 Ui Tools dostarcza klasy do obsługi formularzy
utworzonych przy użyciu Qt Designera.

%package -n Qt6QDocCatch-devel
Summary:	Qt6 DocCatch library - development files
Summary(pl.UTF-8):	Biblioteka Qt6 DocCatch - pliki programistyczne
Group:		X11/Development/Libraries

%description -n Qt6QDocCatch-devel
Header files and static Qt6 DocCatch library.

%description -n Qt6QDocCatch-devel -l pl.UTF-8
Pliki nagłówkowe i statyczna biblioteki Qt6 DocCatch.

%prep
%setup -q -n qttools-everywhere-src-%{version}

%build
# Make sure arg-less sub-invocations will follow our parallel build setting
export CMAKE_BUILD_PARALLEL_LEVEL="%__jobs"
%{?with_samurai:export SAMUFLAGS="%{_smp_mflags}"}
export VERBOSE=1
export CFLAGS="%{rpmcflags}"
export CXXFLAGS="%{rpmcxxflags}"
export LDFLAGS="%{rpmldflags}"

%cmake -B build \
	-GNinja \
	-DBUILD_SHARED_LIBS=ON \
	-DBUILD_WITH_PCH=%{__ON_OFF pch} \
	%{?with_samurai:-DCMAKE_MAKE_PROGRAM:FILEPATH=/usr/bin/samu} \
	-DCMAKE_INSTALL_PREFIX=%{_prefix} \
	-DINSTALL_ARCHDATADIR=%{qt6dir} \
	-DINSTALL_BINDIR=%{qt6dir}/bin \
	-DINSTALL_LIBDIR=%{_libdir} \
	-DINSTALL_LIBEXECDIR=%{qt6dir}/libexec \
	-DINSTALL_DATADIR=%{_datadir}/qt6 \
	-DINSTALL_DOCDIR=%{_docdir}/qt6-doc \
	-DINSTALL_INCLUDEDIR=%{_includedir}/qt6 \
	-DINSTALL_EXAMPLESDIR=%{_examplesdir}/qt6 \
	-DINSTALL_MKSPECSDIR=%{qt6dir}/mkspecs \
	-DINSTALL_PLUGINSDIR=%{qt6dir}/plugins \
	-DINSTALL_QMLDIR=%{qt6dir}/qml \
	-DINSTALL_SYSCONFDIR=%{_sysconfdir}/qt6 \
	-DINSTALL_TRANSLATIONSDIR=%{_datadir}/qt6/translations \
	%{?with_samurai:-DNinja_EXECUTABLE:FILEPATH=/usr/bin/samu} \
	-DQT_BUILD_EXAMPLES=OFF \
	-DQT_DISABLE_RPATH=TRUE \
	-DQT_NO_FEATURE_AUTO_RESET=ON \
	-DQT_GENERATE_SBOM:BOOL=OFF \
	-DQT_FEATURE_kmap2qmap=ON \
	-DQT_FEATURE_qdoc=ON

%{__cmake} --build build --verbose %{_smp_mflags}

%if %{with doc}
%{__cmake} --build build --target docs --verbose %{_smp_mflags}
%endif

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT{%{_sysconfdir}/qt6,%{_bindir},%{_pkgconfigdir},%{qt6dir}/libexec}

DESTDIR=$RPM_BUILD_ROOT %{__cmake} --install build/

%if %{with doc}
DESTDIR=$RPM_BUILD_ROOT %{__cmake} --build build/ --target install_docs
%endif

# junk
%{__rm} -r $RPM_BUILD_ROOT%{_libdir}/objects-PLD

# kill unnecessary -L%{_libdir} from *.prl, *.pc
%{__sed} -i -e "s,-L%{_libdir} \?,,g" \
	$RPM_BUILD_ROOT%{_libdir}/*.prl \
	$RPM_BUILD_ROOT%{_pkgconfigdir}/*.pc

# symlinks in system bin dir
for prog in \
assistant \
designer \
lcheck \
lconvert \
linguist \
lrelease \
lrelease-pro \
ltext2id \
lupdate \
lupdate-pro \
pixeltool \
qdbus \
qdbusviewer \
qdistancefieldgenerator \
qdoc \
qtdiag \
qtplugininfo \
; do
	ln -sfr $RPM_BUILD_ROOT%{qt6dir}/bin/${prog} $RPM_BUILD_ROOT%{_bindir}/${prog}-qt6
done
for prog in \
qhelpgenerator \
qtattributionsscanner \
; do
	ln -sfr $RPM_BUILD_ROOT%{qt6dir}/libexec/${prog} $RPM_BUILD_ROOT%{_bindir}/${prog}-qt6
done

mkdir -p $RPM_BUILD_ROOT%{_examplesdir}/%{name}
cp -a examples/* $RPM_BUILD_ROOT%{_examplesdir}/%{name}

%clean
rm -rf $RPM_BUILD_ROOT

%post	-n Qt6Designer -p /sbin/ldconfig
%postun	-n Qt6Designer -p /sbin/ldconfig

%post	-n Qt6Help -p /sbin/ldconfig
%postun	-n Qt6Help -p /sbin/ldconfig

%post	-n Qt6UiTools -p /sbin/ldconfig
%postun	-n Qt6UiTools -p /sbin/ldconfig

%files
%defattr(644,root,root,755)
# system bindir contains symlinks to qt6dir/bin
%{_bindir}/pixeltool-qt6
%{_bindir}/qtdiag-qt6
%{_bindir}/qtplugininfo-qt6
%attr(755,root,root) %{qt6dir}/bin/kmap2qmap
%attr(755,root,root) %{qt6dir}/bin/pixeltool
%attr(755,root,root) %{qt6dir}/bin/qtdiag
%attr(755,root,root) %{qt6dir}/bin/qtdiag6
%attr(755,root,root) %{qt6dir}/bin/qtplugininfo
# devel?
%{_includedir}/qt6/QtTools
%{_libdir}/cmake/Qt6BuildInternals/StandaloneTests/QtToolsTestsConfig.cmake
%{_libdir}/cmake/Qt6Tools
%{_libdir}/cmake/Qt6ToolsTools
%{_libdir}/cmake/Qt6/FindWrapLibClang.cmake
%{qt6dir}/mkspecs/modules/qt_lib_tools_private.pri
%{qt6dir}/modules/Tools.json

%files -n qt6-doctools
%defattr(644,root,root,755)
%{_bindir}/qdoc-qt6
%{_bindir}/qtattributionsscanner-qt6
%{_bindir}/qdistancefieldgenerator-qt6
%{_bindir}/qhelpgenerator-qt6
%attr(755,root,root) %{qt6dir}/bin/qdistancefieldgenerator
%attr(755,root,root) %{qt6dir}/bin/qdoc
%attr(755,root,root) %{qt6dir}/libexec/qhelpgenerator
%attr(755,root,root) %{qt6dir}/libexec/qtattributionsscanner

%files -n qt6-assistant
%defattr(644,root,root,755)
%{_bindir}/assistant-qt6
%attr(755,root,root) %{qt6dir}/bin/assistant

%files -n qt6-designer
%defattr(644,root,root,755)
%{_bindir}/designer-qt6
%attr(755,root,root) %{qt6dir}/bin/designer

%files -n qt6-linguist
%defattr(644,root,root,755)
%{_bindir}/lcheck-qt6
%{_bindir}/lconvert-qt6
%{_bindir}/linguist-qt6
%{_bindir}/lrelease-pro-qt6
%{_bindir}/lrelease-qt6
%{_bindir}/ltext2id-qt6
%{_bindir}/lupdate-pro-qt6
%{_bindir}/lupdate-qt6
%attr(755,root,root) %{qt6dir}/bin/lcheck
%attr(755,root,root) %{qt6dir}/bin/lconvert
%attr(755,root,root) %{qt6dir}/bin/linguist
%attr(755,root,root) %{qt6dir}/bin/lrelease
%attr(755,root,root) %{qt6dir}/bin/lrelease-pro
%attr(755,root,root) %{qt6dir}/bin/ltext2id
%attr(755,root,root) %{qt6dir}/bin/lupdate
%attr(755,root,root) %{qt6dir}/bin/lupdate-pro
# devel?
%{_datadir}/qt6/phrasebooks
%{_libdir}/cmake/Qt6Linguist
%{_libdir}/cmake/Qt6LinguistTools
%{_pkgconfigdir}/Qt6Linguist.pc
%{qt6dir}/modules/Linguist.json
%{qt6dir}/mkspecs/modules/qt_lib_linguist.pri

%files -n qt6-qdbus
%defattr(644,root,root,755)
%{_bindir}/qdbus-qt6
%{_bindir}/qdbusviewer-qt6
%attr(755,root,root) %{qt6dir}/bin/qdbus
%attr(755,root,root) %{qt6dir}/bin/qdbusviewer

%if %{with doc}
%files doc
%defattr(644,root,root,755)
%{_docdir}/qt6-doc/qdoc
%{_docdir}/qt6-doc/qtassistant
%{_docdir}/qt6-doc/qtdesigner
%{_docdir}/qt6-doc/qtdistancefieldgenerator
%{_docdir}/qt6-doc/qthelp
%{_docdir}/qt6-doc/qtlinguist
%{_docdir}/qt6-doc/qtuitools

%files doc-qch
%defattr(644,root,root,755)
%{_docdir}/qt6-doc/qdoc.qch
%{_docdir}/qt6-doc/qtassistant.qch
%{_docdir}/qt6-doc/qtdesigner.qch
%{_docdir}/qt6-doc/qtdistancefieldgenerator.qch
%{_docdir}/qt6-doc/qthelp.qch
%{_docdir}/qt6-doc/qtlinguist.qch
%{_docdir}/qt6-doc/qtuitools.qch
%endif

%files examples
%defattr(644,root,root,755)
%{_examplesdir}/%{name}

%files -n Qt6Designer
%defattr(644,root,root,755)
%{_libdir}/libQt6Designer.so.*.*.*
%ghost %{_libdir}/libQt6Designer.so.6
%{_libdir}/libQt6DesignerComponents.so.*.*.*
%ghost %{_libdir}/libQt6DesignerComponents.so.6
%dir %{qt6dir}/plugins/designer

%files -n Qt6Designer-devel
%defattr(644,root,root,755)
%{_libdir}/libQt6Designer.so
%{_libdir}/libQt6DesignerComponents.so
%{_libdir}/libQt6Designer.prl
%{_libdir}/libQt6DesignerComponents.prl
%{_includedir}/qt6/QtDesigner
%{_includedir}/qt6/QtDesignerComponents
%{_pkgconfigdir}/Qt6Designer.pc
%dir %{_libdir}/cmake/Qt6Designer
%{_libdir}/cmake/Qt6Designer/Qt6Designer*.cmake
%{_libdir}/cmake/Qt6DesignerComponentsPrivate
%{_libdir}/cmake/Qt6DesignerPrivate
%{qt6dir}/mkspecs/modules/qt_lib_designer.pri
%{qt6dir}/mkspecs/modules/qt_lib_designer_private.pri
%{qt6dir}/mkspecs/modules/qt_lib_designercomponents_private.pri
%{qt6dir}/modules/Designer.json
%{qt6dir}/modules/DesignerComponentsPrivate.json
%{qt6dir}/metatypes/qt6designercomponentsprivate_metatypes.json
%{qt6dir}/metatypes/qt6designer_metatypes.json

%files -n Qt6Designer-plugin-qquickwidget
%defattr(644,root,root,755)
%{qt6dir}/plugins/designer/libqquickwidget.so
%{_libdir}/cmake/Qt6Designer/Qt6QQuickWidgetPlugin*.cmake

%files -n Qt6Help
%defattr(644,root,root,755)
%{_libdir}/libQt6Help.so.*.*.*
%ghost %{_libdir}/libQt6Help.so.6

%files -n Qt6Help-devel
%defattr(644,root,root,755)
%{_libdir}/libQt6Help.so
%{_libdir}/libQt6Help.prl
%{_includedir}/qt6/QtHelp
%{_pkgconfigdir}/Qt6Help.pc
%{_libdir}/cmake/Qt6Help
%{_libdir}/cmake/Qt6HelpPrivate
%{qt6dir}/mkspecs/modules/qt_lib_help.pri
%{qt6dir}/mkspecs/modules/qt_lib_help_private.pri
%{qt6dir}/modules/Help.json
%{qt6dir}/metatypes/qt6help_metatypes.json

%files -n Qt6UiTools
%defattr(644,root,root,755)
%{_libdir}/libQt6UiTools.so.*.*.*
%ghost %{_libdir}/libQt6UiTools.so.6

%files -n Qt6UiTools-devel
%defattr(644,root,root,755)
%{_libdir}/libQt6UiTools.so
%{_libdir}/libQt6UiTools.prl
%{_includedir}/qt6/QtUiPlugin
%{_includedir}/qt6/QtUiTools
%{_pkgconfigdir}/Qt6UiPlugin.pc
%{_pkgconfigdir}/Qt6UiTools.pc
%{_libdir}/cmake/Qt6UiPlugin
%{_libdir}/cmake/Qt6UiTools
%{_libdir}/cmake/Qt6UiToolsPrivate
%{qt6dir}/metatypes/qt6uitools_metatypes.json
%{qt6dir}/mkspecs/modules/qt_lib_uiplugin.pri
%{qt6dir}/mkspecs/modules/qt_lib_uitools.pri
%{qt6dir}/mkspecs/modules/qt_lib_uitools_private.pri
%{qt6dir}/modules/UiPlugin.json
%{qt6dir}/modules/UiTools.json

%files -n Qt6QDocCatch-devel
%defattr(644,root,root,755)
%{_includedir}/qt6/QtQDocCatch
%{_includedir}/qt6/QtQDocCatchConversions
%{_includedir}/qt6/QtQDocCatchGenerators
%{_libdir}/cmake/Qt6QDocCatchConversionsPrivate
%{_libdir}/cmake/Qt6QDocCatchGeneratorsPrivate
%{_libdir}/cmake/Qt6QDocCatchPrivate
%{qt6dir}/mkspecs/modules/qt_lib_qdoccatch_private.pri
%{qt6dir}/mkspecs/modules/qt_lib_qdoccatchconversions_private.pri
%{qt6dir}/mkspecs/modules/qt_lib_qdoccatchgenerators_private.pri
%{qt6dir}/modules/QDocCatchConversionsPrivate.json
%{qt6dir}/modules/QDocCatchGeneratorsPrivate.json
%{qt6dir}/modules/QDocCatchPrivate.json
