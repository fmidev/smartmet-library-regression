%define DIRNAME regression
%define LIBNAME smartmet-%{DIRNAME}
%define SPECNAME smartmet-library-%{DIRNAME}
%define debug_package %{nil}
Summary: regression test library
Name: %{SPECNAME}
Version: 26.11.28
Release: 1%{?dist}.fmi
License: MIT
Group: Development/Libraries
URL: https://github.com/fmidev/smartmet-library-regression
Source0: %{name}.tar.gz
BuildRoot: %{_tmppath}/%{name}-%{version}-%{release}-buildroot-%(%{__id_u} -n)
Provides: %{LIBNAME}
BuildRequires: rpm-build
BuildRequires: make
BuildRequires: gcc-c++
BuildRequires: ImageMagick-c++-devel
BuildRequires: smartmet-utils-devel >= 26.5.22
#TestRequires: gcc-c++
#TestRequires: make
#TestRequires: smartmet-utils-devel >= 26.5.22
#TestRequires: ImageMagick-c++-devel
Obsoletes: libsmartmet-regression < 16.12.20
Obsoletes: libsmartmet-regression-debuginfo < 16.12.20

%description
FMI regression test library

%prep
rm -rf $RPM_BUILD_ROOT

%setup -q -n %{SPECNAME}
 
%build
make %{_smp_mflags}

%install
%makeinstall

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(-,root,root,0775)
%{_includedir}/smartmet/%{DIRNAME}
%{_libdir}/libsmartmet-regression.so
%{_bindir}/smartimagediff_psnr
%{_bindir}/smartimagediff
%{_bindir}/smartpngdiff
%{_mandir}/man1/smartimagediff.1*
%{_mandir}/man1/smartimagediff_psnr.1*
%{_mandir}/man1/smartpngdiff.1*

%changelog
* Sat Nov 28 2026 Andris Pavēnis <andris.pavenis@fmi.fi> 26.11.28-1.fmi
- Only set --rpath for binaries when not using standard prefix

* Fri Nov 27 2026 Andris Pavēnis <andris.pavenis@fmi.fi> 26.11.27-1.fmi
- Repackage: should avoid setting --rpath for executables when not needed

* Sat Oct 24 2026 Mika Heiskanen <mika.heiskanen@fmi.fi> - 26.10.24-1.fmi
- smartimagediff fails on large solid area changes too: pale colour changes such as a recoloured isoband or swapped land and sea colours stayed below the per-pixel thresholds
- smartimagediff tolerates displacements of 1-2 pixels (SID_DISPLACEMENT_RADIUS=2): text rendered by other font library versions passes, a missing feature or changed colour does not. The anti-aliasing flood guard is disabled by default and the cluster limit lowered from 80 to 40 pixels
* Mon Oct 19 2026 Mika Heiskanen <mika.heiskanen@fmi.fi> - 26.10.17-2.fmi
- Repackaged: simultaneous CI runs corrupted the 26.10.17-1 RPMs
* Sat Oct 17 2026 Mika Heiskanen <mika.heiskanen@fmi.fi> - 26.10.17-1.fmi
- Split functions with a cognitive complexity above 25 into smaller helpers, no functional changes

* Fri Oct 16 2026 Mika Heiskanen <mika.heiskanen@fmi.fi> - 26.10.16-1.fmi
- Fixed compiler warnings and clang-tidy findings (unused code, unreachable code, empty statements, member initialization, parameter passing, noexcept), no functional changes

* Sat Oct 03 2026 Mika Heiskanen <mika.heiskanen@fmi.fi> - 26.10.3-1.fmi
- Fail tframe runs with tests that lack an ending macro

* Thu Sep  3 2026 Andris Pavēnis <andris.pavenis@fmi.fi> 26.9.3-1.fmi
- Add man files

* Mon Jun 29 2026 Mika Heiskanen <mika.heiskanen@fmi.fi> 26.6.29-3.fmi
- Fix ImageMagick 6 (RHEL8) build: use the single-Drawable draw() overload
  instead of the batch one (std::list on IM6 vs std::vector on IM7)

* Mon Jun 29 2026 Mika Heiskanen <mika.heiskanen@fmi.fi> 26.6.29-2.fmi
- smartpngdiff: run smartimagediff alongside PSNR in shadow mode (structural
  verdict tag, red-boxed overlay diff image, disagreement marker)

* Mon Jun 29 2026 Mika Heiskanen <mika.heiskanen@fmi.fi> 26.6.29-1.fmi
- Add smartimagediff: structural, anti-aliasing-aware image regression check

* Fri May 22 2026 Andris Pavēnis <andris.pavenis@fmi.fi> 26.5.22-2.fmi
- Import script smartimgdiff

* Fri May 22 2026 Andris Pavēnis <andris.pavenis@fmi.fi> 26.5.22-1.fmi
- Add application smartimagediif_psnr and library libsmartmet-regression

* Mon May  5 2025 Andris Pavēnis <andris.pavenis@fmi.fi> 25.5.5-1.fmi
- Fix misleading message and add real own tests

* Tue Nov 23 2021 Andris Pavēnis <andris.pavenis@fmi.fi> 21.11.23-1.fmi
- Source layout change, warning fix and makefile.inc use

* Thu Jan 14 2021 Mika Heiskanen <mika.heiskanen@fmi.fi> - 21.1.14-1.fmi
- Repackaged smartmet to resolve debuginfo issues

* Thu May  7 2020 Mika Heiskanen <mika.heiskanen@fmi.fi> - 20.5.7-1.fmi
- Removed redundant compilation phases

* Tue Dec 20 2016 Mika Heiskanen <mika.heiskanen@fmi.fi> - 16.12.20-1.fmi
- Switched to open source naming conventions

* Wed Jun 15 2011 mheiskan <mika.heiskanen@fmi.fi> - 11.6.15-1.el6.fmi
- RHEL6 release

* Mon Sep 24 2007 mheiskan <mika.heiskanen@fmi.fi> - 1.0.1-4.el5.fmi
- Fixed "make depend"
- Fixed typos in Makefile

* Fri Sep 14 2007 mheiskan <mika.heiskanen@fmi.fi> - 1.0.1-3.el5.fmi
- Added "make tag" feature

* Thu Sep 13 2007 mheiskan <mika.heiskanen@fmi.fi> - 1.0.1-2.el5.fmi
- Improved make system

* Wed Jul  25 2007 tervo <tervo@xodin.weatherproof.fi> - 
- changed file ownerships into root

* Thu Jun  7 2007 tervo <tervo@xodin.weatherproof.fi> - 
- Initial build

