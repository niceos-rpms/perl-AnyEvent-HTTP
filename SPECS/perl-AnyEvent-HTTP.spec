Name:           perl-AnyEvent-HTTP
Version:        2.25
Release:        1%{?dist}
Summary:        Simple but non-blocking HTTP/HTTPS client
Summary(ru):    Простой неблокирующий HTTP/HTTPS-клиент

License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/AnyEvent-HTTP
Source0:        https://cpan.metacpan.org/authors/id/M/ML/MLEHMANN/AnyEvent-HTTP-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(AnyEvent) >= 5.33
BuildRequires:  perl(AnyEvent::Handle)
BuildRequires:  perl(AnyEvent::Impl::Perl)
BuildRequires:  perl(AnyEvent::Socket)
BuildRequires:  perl(AnyEvent::Util)
BuildRequires:  perl(common::sense) >= 3.3
BuildRequires:  perl(ExtUtils::MakeMaker) >= 6.76
BuildRequires:  perl(Time::Local)
BuildRequires:  perl(URI)

Requires:       perl(AnyEvent) >= 5.33
Requires:       perl(AnyEvent::Handle)
Requires:       perl(AnyEvent::Socket)
Requires:       perl(AnyEvent::Util)
Requires:       perl(common::sense) >= 3.3
Requires:       perl(URI)

%{?perl_default_filter}

%description
This module implements a simple, stateless and non-blocking HTTP client for
AnyEvent. It supports GET/POST and other request methods, redirects, proxies,
basic cookie handling, and connection limits as specified in relevant RFCs.

%description -l ru
Модуль реализует простой, stateless и неблокирующий HTTP-клиент для AnyEvent.
Поддерживает GET/POST и другие методы, редиректы, прокси, базовую работу с
cookies и ограничения числа соединений согласно RFC.

%prep
%autosetup -n AnyEvent-HTTP-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1

%make_build

%install
%make_install

find %{buildroot} -type f -name .packlist -delete
find %{buildroot} -type f -name '*.bs' -size 0 -delete

%perl_process_packlist
%perl_gen_filelist

%{_fixperms} -c %{buildroot}

%check
make %{?_smp_mflags} test

%files -f %{name}.files
%license COPYING
%doc Changes README

%changelog
* Tue Jan 20 2026 NiceOS Team <niceos@ncsgp.ru> - 2.25-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
