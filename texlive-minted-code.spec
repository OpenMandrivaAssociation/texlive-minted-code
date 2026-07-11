%global tl_name minted-code
%global tl_revision 76529

Name:		texlive-%{tl_name}
Epoch:		1
Version:	0.01
Release:	%{tl_revision}.1
Summary:	Predefined environments for typesetting LaTeX code with minted
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/minted-code
License:	lppl1.3
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/minted-code.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/minted-code.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
With package minted one can typeset LaTeX code with unicode characters.
This package minted-code defines several environments to simplify the
application.

