% Tokamak_Field_Visualization.m
% MATLAB script to visualize and tune the total B-field of a tokamak

clear; clc; close all;

%% 1. Define Tokamak Geometry & Field Coefficients (TUNE THESE)
R0 = 3;      % Major radius (distance from Z-axis to plasma center)
a = 1.25;       % Minor radius (radius of the plasma column cross-section)

B0 = 3.5;      % Toroidal field strength coefficient
B_theta_val = 0.3; % Poloidal field strength coefficient (Try 0.05 to 0.3)

%% 2. Create a 3D Grid of Points
% We create a grid slightly larger than the torus volume
grid_res = 25; % Number of points along each axis
x_edge = R0 + a ;
z_edge = a ;

x_range = linspace(-x_edge, x_edge, grid_res);
y_range = linspace(-x_edge, x_edge, grid_res);
z_range = linspace(-z_edge, z_edge, grid_res);

[X, Y, Z] = meshgrid(x_range, y_range, z_range);

%% 3. Calculate Cylindrical/Toroidal Coordinate Matrices
R = sqrt(X.^2 + Y.^2);                  % Major radial distance
r = sqrt((R - R0).^2 + Z.^2);           % Local minor radial distance

%% 4. Initialize Field Components
Bx = zeros(size(X));
By = zeros(size(Y));
Bz = zeros(size(Z));

%% 5. Compute the Field with Denominator Safeguards
eps_safe = 1e-6; % Prevents division by zero at R=0 or r=0
denom = (r .* R) + eps_safe;

% --- Toroidal Field Components ---
Bx_tor = - (B0 * R0 * Y) ./ (R.^2 + eps_safe);
By_tor =   (B0 * R0 * X) ./ (R.^2 + eps_safe);
Bz_tor =   zeros(size(Z));

% --- Poloidal Field Components ---
Bx_pol = B_theta_val * (- (Z .* X) ./ denom);
By_pol = B_theta_val * (- (Z .* Y) ./ denom);
Bz_pol = B_theta_val * ((R - R0) ./ (r + eps_safe));

% --- Total Field ---
Bx_total = Bx_tor + Bx_pol;
By_total = By_tor + By_pol;
Bz_total = Bz_tor + Bz_pol;

%% 6. Bound the Field to the Tokamak Configuration (The Geometric Mask)
% Points outside the minor radius 'a' are set to zero
inside_tokamak = (r <= a);

Bx_total(~inside_tokamak) = 0;
By_total(~inside_tokamak) = 0;
Bz_total(~inside_tokamak) = 0;

%% 7. Plotting the Field Lines via Quiver3
figure('Color', 'w', 'Position', [100, 100, 900, 700]);

% Plot the 3D Quiver
q = quiver3(X, Y, Z, Bx_total, By_total, Bz_total, 1.5, 'LineWidth', 1);
set(q, 'Color', [0 0.4470 0.7410]); % Clean blue vectors

hold on;

%% 8. Optional: Draw a Reference Ring at the Magnetic Axis (R0)
phi_ring = linspace(0, 2*pi, 100);
plot3(R0*cos(phi_ring), R0*sin(phi_ring), zeros(size(phi_ring)), ...
    'r--', 'LineWidth', 2, 'DisplayName', 'Magnetic Axis (R_0)');

%% 9. Adjust Plot Properties for Better Visualization
title(sprintf('Tokamak Total B-Field Vector Map (B_0 = %.2f, B_{\\theta} = %.2f)', B0, B_theta_val), ...
      'FontSize', 12, 'FontWeight', 'bold');
xlabel('X (meters)');
ylabel('Y (meters)');
zlabel('Z (meters)');

axis equal;
grid on;
view(35, 30); % Isometric angle to clearly see the torus wrapping
xlim([-x_edge, x_edge]);
ylim([-x_edge, x_edge]);
zlim([-z_edge, z_edge]);

legend('B Field Vectors', 'Magnetic Axis (R_0)', 'Location', 'best');
hold off;