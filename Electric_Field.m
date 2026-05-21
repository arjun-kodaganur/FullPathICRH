clc;
clear;
close all;

%% Parameters
E0 = 1;              % Electric field amplitude
k  = -16;         % Wave number in x
n  = 27;              % Toroidal mode number
w  = 167e6;         % Angular frequency

R0 = 3;              % Major radius of torus
a  = 1;              % Minor radius (x-z cross section)

%% x-z plane grid
Nx = 80;
Nz = 80;

x = linspace(R0-a, R0+a, Nx);
z = linspace(-a, a, Nz);

[X,Z] = meshgrid(x,z);

%% Keep only points inside poloidal cross section
mask = (X-R0).^2 + Z.^2 <= a^2;

%% Time settings
tmax = 10e-8;
dt = 1e-10;

figure;

for t = 0:dt:tmax
    
    %% Toroidal phase approximation in x-z plane
    %
    % Since we are only looking at one toroidal cross-section,
    % phi can be treated as a constant slice.
    %
    % Example:
    phi = 0;
    
    %% Wave phase
    phase = k*(X-R0) + n*phi - w*t;
    
    %% Electric field components
    Ex = E0*cos(phase);
    Ez = -E0*sin(phase);
    
    %% Apply tokamak cross-section mask
    Ex(~mask) = NaN;
    Ez(~mask) = NaN;
    
    %% Plot vector field
    quiver(X, Z, Ex, Ez, 1.5, 'LineWidth', 1);
    
    axis equal;
    xlim([R0-a R0+a]);
    ylim([-a a]);
    
    xlabel('x');
    ylabel('z');
    
    title(sprintf('Electric Field Evolution at t = %.2f', t));
    
    drawnow;
end