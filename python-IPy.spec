%define oname IPy
Summary:        Python module for handling IPv4 and IPv6 Addresses and Networks
Name:           python-%{oname}
Version:	1.01
Release:	2
URL:            https://github.com/haypo/python-ipy
Source0:	https://files.pythonhosted.org/packages/64/a4/9c0d88d95666ff1571d7baec6c5e26abc08051801feb6e6ddf40f6027e22/IPy-1.01.tar.gz
License:        BSD
BuildRequires:	pkgconfig(python)
BuildRequires:	python-setuptools
BuildArch:      noarch
Provides:	python3-%{oname} = %{EVRD}

%description
IPy is a Python module for handling IPv4 and IPv6 Addresses and Networks 
in a fashion similar to perl's Net::IP and friends. The IP class allows 
a comfortable parsing and handling for most notations in use for IPv4 
and IPv6 Addresses and Networks.

%prep
%setup -q -n %{oname}-%{version}

%build
%py3_build

%install
%py3_install

%files
%license COPYING
%doc AUTHORS ChangeLog
%{python3_sitelib}/%{oname}*
%{python3_sitelib}/__pycache__/%{oname}*
