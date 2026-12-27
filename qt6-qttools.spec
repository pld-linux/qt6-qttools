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
%bcond_without	qt3d				# Qt 3d
%bcond_without	qtquick3d			# Qt Quick3d
%bcond_without	qtquick3dphysics		# Qt Quick3d Physics
%bcond_with	qtwebengine			# Qt WebView WebEngine plugin
# -- features
%bcond_without	cups				# CUPS printing support
%bcond_with	directfb			# DirectFB platform support
%bcond_without	egl				# EGL (EGLFS, minimal EGL) platform support
%bcond_with	fbx				# Autodesk FBX SDK support (proprietary)
%bcond_without	gtk				# GTK+ theme integration
%bcond_without	kerberos5			# KRB5 GSSAPI Support
%bcond_without	kms				# KMS platform support
%bcond_without	libinput			# libinput support
%bcond_with	opengl_desktop			# Use "desktop" OpenGL API
%bcond_without	openxr				# XR devices support
%bcond_with	gles				# Use OpenGL ES API
%bcond_without	pch				# pch (pre-compiled headers) in qmake
%bcond_without	statx				# build without statx()
%bcond_with	systemd				# logging to journald
%bcond_without	tslib				# tslib support
# -- databases
%bcond_without	mysql				# MySQL plugin
%bcond_without	odbc				# unixODBC plugin
%bcond_without	pgsql				# PostgreSQL plugin
%bcond_without	sqlite3				# SQLite3 plugin
%bcond_without	ibase				# ibase (InterBase/Firebird) plugin
%bcond_with	ibmdb2				# IBM DB2 support
%bcond_with	oci				# OCI (Oracle) support
# -- SIMD CPU instructions
%bcond_with	sse2				# use SSE2 instructions
%bcond_with	sse3				# use SSE3 instructions (since: Intel middle Pentium4, AMD Athlon64)
%bcond_with	ssse3				# use SSSE3 instructions (Intel since Core2, Via Nano)
%bcond_with	sse41				# use SSE4.1 instructions (Intel since middle Core2)
%bcond_with	sse42				# use SSE4.2 instructions (the same)
%bcond_with	avx				# use AVX instructions (Intel since Sandy Bridge, AMD since Bulldozer)
%bcond_with	avx2				# use AVX2 instructions (Intel since Haswell)
# -- build system
%bcond_with	samurai				# use ninja instead of samurai
%bcond_with	bootstrap			# bootstrap build

%if %{with bootstrap}
%undefine	with_qtwebengine
%endif

%ifnarch %{ix86} %{x8664} x32 sparc sparcv9 alpha ppc
%undefine	with_ibase
%endif
%ifarch	athlon
%define		with_3dnow	1
%endif
%ifarch athlon pentium3 pentium4 %{x8664} x32
%define		with_mmx	1
%endif
%ifarch pentium4 %{x8664} x32
%define		with_sse2	1
%endif
# QTBUG-36129
%ifnarch %{arm} aarch64
%define		with_red_reloc	1
%endif
%ifnarch %{x8664} aarch64
%undefine	with_qtwebengine
%endif
%if %{without qtquick3d}
%undefine	with_qtquick3dphysics
%endif
%ifarch %{x86_with_sse} %{arm_with_neon}
%define		with_simd	1
%endif
%ifnarch %{x86_with_sse2} %{arm_with_neon}
%undefine	with_qtquick3dphysics
%endif
%ifarch x32
%undefine	with_qtquick3dphysics
%endif
%define		specflags	%{!?with_simd:-DDISABLE_SIMD -DPFFFT_SIMD_DISABLE}

# cmake autogen (moc/uic/rcc) spawns many threads per job; on high-core
# machines this exhausts RLIMIT_NPROC and aborts the build. Cap to 16.
%define		_smp_ncpus_max	16

%define		icu_abi		78
%define		next_icu_abi	%(echo $((%{icu_abi} + 1)))

%if %{without opengl_desktop} && %{without gles}
%ifarch %{arm} aarch64
%define		with_gles		1
%else
%define		with_opengl_desktop	1
%endif
%endif

%ifarch %{x8664} aarch64 armv7hl armv7hnl pentium4
%define		with_qml_jit	1
%endif

%if %{without qtquick3d}
%undefine	with_openxr
%endif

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
%{?with_directfb:BuildRequires:	DirectFB-devel}
BuildRequires:	EGL-devel
%{?with_ibase:BuildRequires:	Firebird-devel}
BuildRequires:	GConf2-devel
%if %{with kms}
BuildRequires:	Mesa-libgbm-devel
%endif
BuildRequires:	OpenGL-devel
%if %{with kms} || %{with gles}
BuildRequires:	OpenGLESv2-devel
%endif
%{?with_gles:BuildRequires:	OpenGLESv3-devel}
%{?with_openxr:BuildRequires:	OpenXR-devel >= 1.0.29}
%{?with_qtwebengine:BuildRequires:	Qt6WebEngine-devel}
BuildRequires:	Vulkan-Loader-devel
BuildRequires:	alsa-lib-devel
%if %{with qt3d} || %{with qtquick3d}
BuildRequires:	assimp-devel >= 5
%endif
BuildRequires:	at-spi2-core-devel
BuildRequires:	bluez-libs-devel
# qdoc
BuildRequires:	clang-devel
BuildRequires:	cmake >= 3.22
%{?with_cups:BuildRequires:	cups-devel >= 1.4}
BuildRequires:	dbus-devel >= 1.2
BuildRequires:	double-conversion-devel
%{?with_fbx:BuildRequires:	fbxsdk-devel}
BuildRequires:	ffmpeg-devel
BuildRequires:	flite-devel
BuildRequires:	fontconfig-devel
BuildRequires:	freetype-devel >= 2.2.0
%{?with_pch:BuildRequires:	gcc >= 5:4.0}
BuildRequires:	gdb
BuildRequires:	glib2-devel >= 1:2.32.0
BuildRequires:	grpc-devel
BuildRequires:	gstreamer-devel >= 1.0
BuildRequires:	gstreamer-gl-devel >= 1.0
BuildRequires:	gstreamer-plugins-bad-devel >= 1.0
BuildRequires:	gstreamer-plugins-base-devel >= 1.0
%{?with_gtk:BuildRequires:	gtk+3-devel >= 3.6}
BuildRequires:	gypsy-devel
BuildRequires:	harfbuzz-devel >= 4.3.0
BuildRequires:	harfbuzz-subset-devel >= 4.3.0
%{?with_kerberos5:BuildRequires:	heimdal-devel}
BuildRequires:	hunspell-devel
%{?with_ibmdb2:BuildRequires:	ibm-db2-clidriver-devel}
BuildRequires:	jasper-devel
BuildRequires:	lcms2-devel
BuildRequires:	libb2-devel
%if %{with kms}
BuildRequires:	libdrm-devel
%endif
# see dependency on libicu version below
BuildRequires:	libicu-devel < %{next_icu_abi}
BuildRequires:	libicu-devel >= %{icu_abi}
%{?with_libinput:BuildRequires:	libinput-devel}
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
%{?with_mysql:BuildRequires:	mysql-devel}
%{!?with_samurai:BuildRequires:	ninja >= 1.7.2}
BuildRequires:	openssl-devel >= 1.1.1
BuildRequires:	opus-devel >= 1.3.1
%{?with_oci:BuildRequires:	oracle-instantclient-devel}
BuildRequires:	pciutils-devel
BuildRequires:	pcre2-16-devel >= 10.20
BuildRequires:	pcsc-lite-devel
BuildRequires:	pipewire-devel >= 0.3
BuildRequires:	pkgconfig
BuildRequires:	poppler-cpp-devel
%{?with_pgsql:BuildRequires:	postgresql-devel}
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
%{?with_sqlite3:BuildRequires:	sqlite3-devel}
%{?with_systemd:BuildRequires:	systemd-devel}
BuildRequires:	tar >= 1:1.22
%{?with_tslib:BuildRequires:	tslib-devel}
BuildRequires:	udev-devel
%{?with_odbc:BuildRequires:	unixODBC-devel >= 2.3.0}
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
# androiddeployqt,androidtestrunner: Core
# pixeltool: Core, Gui, Widgets
# qtdiag: Core Gui Network OpenGL Widgets
# qtpaths: Core
# qtplugininfo: Core
Requires:	Qt6Core = %{version}
Requires:	Qt6Gui = %{version}
Requires:	Qt6Widgets = %{version}
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%define		_enable_debug_packages	0

%define		filterout	-flto

%define		qt6dir		%{_libdir}/qt6

%description
Qt is a cross-platform application and UI framework. Using Qt, you can
write web-enabled applications once and deploy them across desktop,
mobile and embedded systems without rewriting the source code.

This package contains additional tools for building Qt applications.

%description
Qt to wieloplatformowy szkielet aplikacji i interfejsów użytkownika.
Przy użyciu Qt można pisać aplikacje powiązane z WWW i wdrażać je w
systemach biurkowych, przenośnych i wbudowanych bez przepisywania kodu
źródłowego.

Ten pakiet zawiera dodatkowe narzędzia do budowania aplikacji Qt.

%package -n qt6-doctools
Summary:	Qt6 doc tools package
Group:		X11/Development/Tools
# qdistancefieldgenerator: Core Gui Quick Widgets
# qdoc: Core, Qml, clang-libs, llvm-libs
# qhelpgenerator: Core, Gui, Help Sql; sqldriver-sqlite3 to work
# qtattributionsscanner: Core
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
# assistant: Core, Gui, Help, Network, PrintSupport, Sql, Widgets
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
# lconvert,lrelease*,lupdate-pro: Core
# linguist: Core, Gui, PrintSupport, UiTools, Widgets
# lupdate: Core, Qml, clang-libs, llvm-libs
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
# qdbus: Core, DBus, Xml
# qdbusviewer: Core, DBus, Gui, Widgets, Xml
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
	%{?with_ibmdb2:-DDB2_INCLUDE_DIR=%{_libdir}/clidriver/include} \
	-DBUILD_SHARED_LIBS=ON \
	-DBUILD_WITH_PCH=%{__ON_OFF pch} \
	-DBUILD_qt3d=%{__ON_OFF qt3d} \
	-DBUILD_qtquick3d=%{__ON_OFF qtquick3d} \
	-DBUILD_qtquick3dphysics=%{__ON_OFF qtquick3dphysics} \
	-DBUILD_qtwebengine=OFF \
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
	%{?with_oci:-DOracle_INCLUDE_DIR=%{_includedir}/oracle/client} \
	-DQT_BUILD_EXAMPLES=OFF \
	-DQT_DISABLE_RPATH=TRUE \
	-DQT_NO_FEATURE_AUTO_RESET=ON \
	-DQT_FEATURE_accessibility=ON \
	-DQT_FEATURE_avx2=%{__ON_OFF avx2} \
	-DQT_FEATURE_avx=%{__ON_OFF avx} \
	-DQT_FEATURE_cups=%{__ON_OFF cups} \
	-DQT_FEATURE_dbus_linked=ON \
	-DQT_FEATURE_directfb=%{__ON_OFF directfb} \
	-DQT_FEATURE_eglfs=%{__ON_OFF egl} \
	-DQT_FEATURE_enable_new_dtags=ON \
	-DQT_FEATURE_fontconfig=ON \
	-DQT_FEATURE_glib=ON \
	-DQT_FEATURE_gtk3=%{__ON_OFF gtk} \
	-DQT_FEATURE_icu=ON \
	-DQT_FEATURE_journald=%{__ON_OFF systemd} \
	-DQT_FEATURE_kms=%{__ON_OFF kms} \
	-DQT_FEATURE_libinput=%{__ON_OFF libinput} \
	-DQT_FEATURE_opengl_desktop=%{__ON_OFF opengl_desktop} \
	-DQT_FEATURE_opengles2=%{__ON_OFF gles} \
	-DQT_FEATURE_openssl_linked=ON \
	-DQT_FEATURE_qml_jit=%{__ON_OFF qml_jit} \
	-DQT_FEATURE_quick3dxr_openxr=%{__ON_OFF openxr} \
	-DQT_FEATURE_reduce_relocations=%{__ON_OFF red_reloc} \
	-DQT_FEATURE_relocatable=OFF \
	-DQT_FEATURE_rpath=OFF \
	-DQT_FEATURE_separate_debug_info=OFF \
	-DQT_FEATURE_sql_db2=%{__ON_OFF ibmdb2} \
	-DQT_FEATURE_sql_ibase=%{__ON_OFF ibase} \
	-DQT_FEATURE_sql_mysql=%{__ON_OFF mysql} \
	-DQT_FEATURE_sql_oci=%{__ON_OFF oci} \
	-DQT_FEATURE_sql_odbc=%{__ON_OFF odbc} \
	-DQT_FEATURE_sql_psql=%{__ON_OFF pgsql} \
	-DQT_FEATURE_sql_sqlite=%{__ON_OFF sqlite3} \
	-DQT_FEATURE_sse2=%{__ON_OFF sse2} \
	-DQT_FEATURE_sse3=%{__ON_OFF sse3} \
	-DQT_FEATURE_sse4_1=%{__ON_OFF sse41} \
	-DQT_FEATURE_sse4_2=%{__ON_OFF sse42} \
	-DQT_FEATURE_ssse3=%{__ON_OFF ssse3} \
	-DQT_FEATURE_statx=%{__ON_OFF statx} \
	-DQT_FEATURE_qdoc=ON \
	-DQT_FEATURE_system_doubleconversion=ON \
	-DQT_FEATURE_system_freetype=ON \
	-DQT_FEATURE_system_harfbuzz=ON \
	-DQT_FEATURE_system_jpeg=ON \
	-DQT_FEATURE_system_libjpeg=ON \
	-DQT_FEATURE_system_libpng=ON \
	%{?with_openxr:-DQT_FEATURE_system_openxr=ON} \
	-DQT_FEATURE_system_pcre2=ON \
	-DQT_FEATURE_system_png=ON \
	-DQT_FEATURE_system_sqlite=ON \
	-DQT_FEATURE_system_zlib=ON \
	-DQT_FEATURE_tslib=%{__ON_OFF tslib} \
	-DQT_FEATURE_use_gold_linker=ON \
	-DQT_FEATURE_xcb=ON \
	-DQT_FEATURE_xcb_sm=ON \
	-DQT_FEATURE_xkbcommon=ON \
	-DQT_GENERATE_SBOM:BOOL=OFF

%{__cmake} --build build --verbose %{_smp_mflags}

%if %{with doc}
%{__cmake} --build build --target docs --verbose %{_smp_mflags}
%endif

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT{%{_sysconfdir}/qt6,%{_bindir},%{_pkgconfigdir},%{qt6dir}/libexec}

# for QtSolutions (qtlockedfile, qtsingleapplication, etc)
install -d $RPM_BUILD_ROOT%{_includedir}/qt6/QtSolutions

DESTDIR=$RPM_BUILD_ROOT %{__cmake} --install build/

%if %{with doc}
DESTDIR=$RPM_BUILD_ROOT %{__cmake} --build build/ --target install_docs

# win32 only
%{__rm} -r $RPM_BUILD_ROOT%{_docdir}/qt6-doc/activeqt*
%{__rm} -r $RPM_BUILD_ROOT%{_docdir}/qt6-doc/qtdoc/activeqt*
%{__rm} -r $RPM_BUILD_ROOT%{_docdir}/qt6-doc/qtdoc/qt-activex*

# qtopenapi component not built yet (TODO)
%{__rm} -r $RPM_BUILD_ROOT%{_docdir}/qt6-doc/qtopenapi
%{__rm} $RPM_BUILD_ROOT%{_docdir}/qt6-doc/qtopenapi.qch

# junk
%{__rm} -r $RPM_BUILD_ROOT%{qt6dir}/mkspecs/qtdoc_dummy_file.txt
%endif

# junk
%{__rm} -r $RPM_BUILD_ROOT%{_libdir}/objects-PLD

# kill unnecessary -L%{_libdir} from *.prl, *.pc
%{__sed} -i -e "s,-L%{_libdir} \?,,g" \
	$RPM_BUILD_ROOT%{_libdir}/*.prl \
	$RPM_BUILD_ROOT%{_pkgconfigdir}/*.pc

# symlinks in system bin dir
cd $RPM_BUILD_ROOT%{_bindir}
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
qtplugininfo ; do
	ln -sf ../%{_lib}/qt6/bin/${prog} ${prog}-qt6
done
for prog in \
qhelpgenerator \
qtattributionsscanner \
; do
	ln -sf ../%{_lib}/qt6/libexec/${prog} ${prog}-qt6
done
cd -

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
#%attr(755,root,root) %{qt6dir}/bin/kmap2qmap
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
